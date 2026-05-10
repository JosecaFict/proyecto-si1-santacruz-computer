from django.db import models


class RolUsuario(models.TextChoices):
    ADMIN    = 'admin',    'Administrador'
    VENDEDOR = 'vendedor', 'Vendedor'


class Usuario(models.Model):
    id               = models.AutoField(primary_key=True, db_column='idusuario')
    nombre_completo  = models.CharField(max_length=150)
    username         = models.CharField(max_length=50, unique=True)
    password_hash    = models.TextField()
    rol              = models.CharField(max_length=30, choices=RolUsuario.choices)
    activo           = models.BooleanField(default=True)
    email            = models.CharField(max_length=100, blank=True, null=True)
    telefono         = models.CharField(max_length=20, blank=True, null=True)
    ciudad           = models.CharField(max_length=100, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)

    class Meta:
        managed             = False
        db_table            = 'usuario'
        verbose_name        = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return self.username


class Cliente(models.Model):
    id               = models.AutoField(primary_key=True, db_column='idcliente')
    nombre           = models.CharField(max_length=150)
    apellido         = models.CharField(max_length=150)
    usuario_login    = models.CharField(max_length=50, unique=True, blank=True, null=True)
    correo           = models.CharField(max_length=100, unique=True, blank=True, null=True)
    sexo             = models.CharField(max_length=20, blank=True, null=True)
    ciudad           = models.CharField(max_length=100, blank=True, null=True)
    telefono         = models.CharField(max_length=20, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    nit_ci           = models.CharField(max_length=20, blank=True, null=True)
    razon_social     = models.CharField(max_length=150, blank=True, null=True)
    password         = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed             = False
        db_table            = 'cliente'
        verbose_name        = 'Cliente'
        verbose_name_plural = 'Clientes'

    def __str__(self):
        return f'{self.nombre} {self.apellido}'


class OTPRecovery(models.Model):
    usuario_id = models.IntegerField()
    email      = models.CharField(max_length=100)
    code       = models.CharField(max_length=6)
    expires_at = models.DateTimeField()
    used       = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed  = False
        db_table = 'otp_recovery'
