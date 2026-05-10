from django.db import models


class AccionBitacora(models.TextChoices):
    LOGIN    = 'LOGIN',    'Inicio de Sesión'
    LOGOUT   = 'LOGOUT',  'Cierre de Sesión'
    CREATE   = 'CREATE',  'Creación'
    UPDATE   = 'UPDATE',  'Actualización'
    DELETE   = 'DELETE',  'Eliminación'
    STOCK    = 'STOCK',   'Ajuste de Stock'
    VENTA    = 'VENTA',   'Venta'
    COMPRA   = 'COMPRA',  'Compra'
    RESET_PW = 'RESET_PW','Cambio de Contraseña'


class Bitacora(models.Model):
    id             = models.AutoField(primary_key=True, db_column='idbitacora')
    usuario        = models.ForeignKey(
        'users.Usuario',
        on_delete=models.SET_NULL,
        null=True, blank=True,
        db_column='idusuario',
        related_name='bitacoras',
    )
    usuario_nombre = models.CharField(max_length=100, default='')
    usuario_rol    = models.CharField(max_length=20, default='')
    accion         = models.CharField(max_length=30, choices=AccionBitacora.choices)
    modulo         = models.CharField(max_length=50)
    descripcion    = models.TextField()
    ip_address     = models.CharField(max_length=45, null=True, blank=True)
    fecha          = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed             = False
        db_table            = 'bitacora'
        ordering            = ['-fecha']
        verbose_name        = 'Registro de Bitácora'
        verbose_name_plural = 'Registros de Bitácora'

    def __str__(self):
        return f"{self.accion} — {self.modulo} — {self.usuario_nombre}"
