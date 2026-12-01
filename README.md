# Miraflores Pacific Hotel — despliegue público

El repositorio contiene el lanzador de Render y el paquete completo de la web. La aplicación mantiene HTML, CSS y JavaScript, con una API Python. En local usa SQLite; al publicarse usa PostgreSQL de Supabase.

## Publicación (una sola vez)

1. Crea un proyecto gratuito en [Supabase](https://supabase.com/).
2. Abre **Connect** en el panel de Supabase, elige **Session pooler** y copia la URI PostgreSQL. Elige el puerto `5432`, no el `6543` de Transaction pooler. Sustituye la contraseña de base de datos si la URI muestra un marcador. Mantén `sslmode=require`. No pegues la cadena en GitHub ni en mensajes públicos.
3. En [Render](https://render.com/) selecciona **New → Blueprint**, conecta `4ttr1k/Taller` y despliega el archivo `render.yaml` de la rama `main`.
4. Cuando Render solicite las variables privadas, introduce `DATABASE_URL` (la URI de Supabase) y `ADMIN_PASSWORD` (elige una contraseña para el administrador). `ADMIN_EMAIL` se configura como `admin@mail.com`.
5. Cuando el servicio termine de desplegarse, abre su URL `https://...onrender.com`. Comprueba `https://...onrender.com/api/health`; debe responder con `{"status":"ok","database":"postgresql"}`.

La aplicación crea sus tablas automáticamente al primer arranque. No hace falta ejecutar SQL manualmente.

## Cuenta administrativa

Correo: `admin@mail.com`.
Contraseña: el valor privado que se configure en Render como `ADMIN_PASSWORD`. Si se deja sin configurar, para la demostración se usa `123456`; se recomienda configurar una contraseña propia antes de hacer público el sitio.

## Qué se conserva

- Las siete páginas principales y las páginas complementarias.
- Registro, login, sesiones persistentes, cierre de sesión y contraseña visible/oculta.
- Reservas compartidas entre dispositivos, validación de fechas, cancelación y confirmación administrativa.
- Consultas de contacto y su seguimiento en intranet.
- Imágenes, incluida la fachada de bienvenida, y el enlace de Instagram.

Los datos compartidos (cuentas, sesiones, reservas, consultas y notificaciones) se guardan en PostgreSQL. Las contraseñas se almacenan con PBKDF2, no en texto plano.

## Ejecución local

Extrae `hotel-source.zip` o usa el ZIP del proyecto y ejecuta `INICIAR_SITIO.bat` (requiere Python 3). En local, al no existir `DATABASE_URL`, el servidor crea `data/hotel.db` con SQLite.

## Límites del plan gratuito

Render puede suspender un servicio gratuito tras 15 minutos sin tráfico y la primera petición posterior puede tardar alrededor de un minuto. Supabase Free puede pausar un proyecto después de una semana de poca actividad. Antes de exponer, abre el sitio unos minutos antes y verifica el login, una reserva de prueba y el panel administrativo. Conserva una copia local de respaldo.
