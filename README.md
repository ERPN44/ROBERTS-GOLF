# ROBERTS GOLF

Proyecto independiente para administrar el grupo Roberts.

## Firebase
Proyecto: `app-golf-99386`. Firestore en la ubicación multi-región `nam5`. La configuración web se guarda localmente en `.env.local`, nunca en este repositorio público.

## Acceso inicial v0.4.0
- Inicio de sesión con Firebase Authentication (correo y contraseña).
- Correo designado para Administrador General: `emilioperez8114@gmail.com`.
- El primer acceso crea `roles/{uid}` únicamente si el correo coincide y está verificado.
- El documento de rol no puede modificarse ni eliminarse desde el cliente.
- Las demás colecciones de Firestore permanecen bloqueadas hasta implementar y probar reglas por rol.

Antes del primer acceso, verifica el correo del Administrador General en Firebase Authentication. Después de publicar esta versión y desplegar las reglas, inicia sesión con esa cuenta.

## Estado y limitaciones
Esta versión incorpora el acceso y el bootstrap protegido del rol inicial. No implementa todavía los módulos productivos de jugadores, jornadas, scores, finanzas ni la migración histórica. No se declara conexión desplegada hasta completar build, pruebas y despliegue.

## Reglas de negocio
- Un Administrador General y varios Administradores Autorizados.
- Solo el Administrador General podrá crear o revocar administradores, mediante backend seguro.
- Los jugadores se desactivan; nunca se eliminan físicamente.
- Scores, handicaps, jornadas y movimientos históricos se conservan.
- Los movimientos financieros definitivos requieren autorización.
- Ningún cambio debe borrar ni sobrescribir información histórica.
