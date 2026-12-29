# ROBERTS GOLF v1.0.0

Aplicación web con Firebase Authentication y Cloud Firestore para administrar el grupo Roberts.

## Configuración
Proyecto Firebase: `app-golf-99386`; Firestore `nam5`. Crear `.env.local` desde `.env.example` y completar las seis variables web. No subir secretos ni el archivo local.

## Publicación
```bash
npm install
npm run build
npx firebase login
npx firebase use app-golf-99386
npx firebase deploy --only firestore:rules,firestore:indexes,hosting
```

## Funciones implementadas
- Acceso con correo y contraseña; bootstrap del Administrador General designado sin requisito de correo verificado.
- Padrón de jugadores: alta, edición, baja lógica y reactivación.
- Jornadas y captura de scores de 18 hoyos por jugador.
- Handicap editable y bitácora de ajustes.
- Movimientos de tesorería pendientes de autorización.
- Panel general y reportes operativos básicos.

## Alcance pendiente antes de declarar equivalencia con el Excel
El libro original contiene 39 hojas con historiales individuales, handicaps, resultados semanales/anuales, acumulados y tesorería. Esta versión aún no migra ni concilia esas 39 hojas y no implementa todavía el algoritmo histórico completo de handicap, los reportes de resultados del Excel ni el proceso backend de nombramiento/revocación de administradores y autorización financiera. Debe tratarse como primera versión funcional, no como reemplazo validado del libro. Conservar el Excel original como respaldo y no borrar datos históricos.
