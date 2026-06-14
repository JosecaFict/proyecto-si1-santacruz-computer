"""
brevo_service.py — Envío de emails transaccionales vía Brevo (ex Sendinblue).

Usa la API HTTP de Brevo en lugar de SMTP — más confiable en plataformas como
Railway, donde algunos puertos SMTP salientes están bloqueados.

Variables de entorno requeridas (Railway o .env):
  BREVO_API_KEY      — API key (xkeysib-...) generada en app.brevo.com
  BREVO_FROM_EMAIL   — Email remitente verificado en Brevo
  BREVO_FROM_NAME    — Nombre del remitente (ej. "Santa Cruz Computer")
  BREVO_OTP_SUBJECT  — Asunto del email de OTP (opcional, tiene default)

Docs: https://developers.brevo.com/reference/sendtransacemail
"""
import logging
import os

import requests

logger = logging.getLogger(__name__)

BREVO_ENDPOINT = 'https://api.brevo.com/v3/smtp/email'


def enviar_otp(destinatario_email: str, codigo: str, nombre: str = '') -> bool:
    """
    Envía el email de OTP de recuperación de contraseña.
    Devuelve True si Brevo aceptó el mensaje, False en caso de error.
    """
    api_key    = os.environ.get('BREVO_API_KEY', '').strip()
    from_email = os.environ.get('BREVO_FROM_EMAIL', '').strip()
    from_name  = os.environ.get('BREVO_FROM_NAME', 'Santa Cruz Computer').strip()
    subject    = os.environ.get(
        'BREVO_OTP_SUBJECT',
        'Tu código de recuperación - Santa Cruz Computer',
    ).strip()

    if not api_key or not from_email:
        logger.error('Brevo no configurado: faltan BREVO_API_KEY o BREVO_FROM_EMAIL')
        return False

    saludo = f'Hola {nombre.strip()},' if nombre and nombre.strip() else 'Hola,'

    html_content = f"""\
<!DOCTYPE html>
<html lang="es">
<head><meta charset="UTF-8"></head>
<body style="margin:0;padding:0;background:#f4f6f9;font-family:Arial,Helvetica,sans-serif;color:#333;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f6f9;padding:32px 16px;">
    <tr>
      <td align="center">
        <table width="560" cellpadding="0" cellspacing="0" style="background:#ffffff;border-radius:12px;overflow:hidden;box-shadow:0 2px 8px rgba(0,0,0,0.06);">
          <tr>
            <td style="background:#1e3a5f;padding:24px;text-align:center;">
              <h1 style="color:#ffffff;margin:0;font-size:22px;">Santa Cruz Computer</h1>
              <p style="color:#cfd8e3;margin:6px 0 0;font-size:13px;">Recuperación de contraseña</p>
            </td>
          </tr>
          <tr>
            <td style="padding:28px 32px;">
              <p style="font-size:15px;margin:0 0 16px;">{saludo}</p>
              <p style="font-size:14px;line-height:1.55;margin:0 0 20px;">
                Recibiste este correo porque solicitaste recuperar tu contraseña en Santa Cruz Computer.
                Usá el siguiente código para continuar con el proceso:
              </p>
              <div style="background:#f0f5ff;border:1px dashed #1e3a5f;border-radius:8px;padding:18px;text-align:center;margin:0 0 22px;">
                <p style="font-size:12px;color:#666;margin:0 0 6px;letter-spacing:1px;">CÓDIGO DE VERIFICACIÓN</p>
                <p style="font-size:32px;font-weight:bold;color:#1e3a5f;margin:0;letter-spacing:8px;font-family:'Courier New',monospace;">{codigo}</p>
              </div>
              <p style="font-size:13px;color:#666;line-height:1.55;margin:0 0 8px;">
                Este código es válido por <strong>10 minutos</strong>.
              </p>
              <p style="font-size:13px;color:#666;line-height:1.55;margin:0;">
                Si no solicitaste este cambio, podés ignorar este mensaje con tranquilidad — tu contraseña actual seguirá funcionando.
              </p>
            </td>
          </tr>
          <tr>
            <td style="background:#fafbfc;padding:18px;text-align:center;border-top:1px solid #eee;">
              <p style="font-size:12px;color:#888;margin:0;">— Equipo Santa Cruz Computer</p>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>"""

    text_content = (
        f'{saludo}\n\n'
        f'Recibiste este correo porque solicitaste recuperar tu contraseña en Santa Cruz Computer.\n\n'
        f'Tu código de verificación es: {codigo}\n\n'
        f'Este código es válido por 10 minutos.\n'
        f'Si no solicitaste este cambio, podés ignorar este mensaje.\n\n'
        f'— Equipo Santa Cruz Computer'
    )

    payload = {
        'sender':      {'name': from_name, 'email': from_email},
        'to':          [{'email': destinatario_email}],
        'subject':     subject,
        'htmlContent': html_content,
        'textContent': text_content,
    }

    headers = {
        'accept':       'application/json',
        'api-key':      api_key,
        'content-type': 'application/json',
    }

    try:
        response = requests.post(BREVO_ENDPOINT, json=payload, headers=headers, timeout=10)
    except requests.RequestException as e:
        logger.error(f'Brevo: error de red al enviar OTP a {destinatario_email}: {e}')
        return False

    if response.status_code in (200, 201, 202):
        logger.info(f'Brevo: OTP enviado a {destinatario_email}')
        return True

    logger.error(
        f'Brevo: respuesta inesperada al enviar OTP a {destinatario_email} '
        f'(status={response.status_code}, body={response.text[:300]})'
    )
    return False
