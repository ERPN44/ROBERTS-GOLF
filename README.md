# ROBERTS GOLF

Proyecto independiente para administrar el grupo Roberts.

## Firebase
Proyecto: `app-golf-99386`. Firestore creado en la ubicación multi-región `nam5`. La configuración del SDK web se guarda localmente en `.env.local`, nunca en este repositorio público.

## Estado actual del repositorio
Este repositorio contiene el esqueleto inicial de Vite, el archivo de configuración Firebase de ejemplo y reglas Firestore cerradas por defecto. Todavía no representa una aplicación productiva ni una conexión desplegada a Firestore.

## Próximos pasos obligatorios
1. Integrar el resto del proyecto de aplicación y las funciones backend.
2. Ejecutar pruebas de compilación y Firebase Emulator Suite.
3. Configurar Authentication sin registro público.
4. Diseñar y probar reglas por roles; no abrir escrituras hasta validarlas.
5. Desplegar funciones y reglas en el proyecto de desarrollo.
6. Configurar respaldos y probar restauración.
7. Migrar el Excel con conciliación y respaldo previo.

## Reglas de negocio
- Un Administrador General y varios Administradores Autorizados.
- Los jugadores se desactivan; nunca se eliminan físicamente.
- Los scores, handicaps, jornadas y movimientos históricos se conservan.
- Los movimientos financieros definitivos requieren autorización.
- Ningún cambio debe borrar ni sobrescribir información histórica.
