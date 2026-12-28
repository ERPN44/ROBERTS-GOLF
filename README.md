# ROBERTS GOLF

Aplicación web independiente para administrar el grupo Roberts.

## Estado
Base inicial preparada para Firebase. Aún no se deben capturar datos reales ni considerar el sistema productivo hasta probar autenticación, reglas, funciones, respaldos y migración.

## Firebase
Proyecto configurado para el ID `app-golf-99386`. La configuración web se debe colocar localmente en `.env.local`; nunca subir ese archivo al repositorio.

1. Copiar `.env.example` a `.env.local`.
2. Completar las variables VITE_FIREBASE_* con la configuración de la app web.
3. Ejecutar `npm install` y `npm run dev`.
4. Desplegar reglas Firestore solo después de revisarlas y probarlas en emuladores.

## Seguridad
- No habilitar registro público.
- No poner claves privadas de Admin SDK en el frontend.
- Reglas Firestore cerradas por defecto.
- Los roles deben ser asignados por el Administrador General desde backend confiable.
- Nunca eliminar físicamente jugadores; usar estado activo/inactivo y conservar el historial.

## Módulos previstos
Jornadas, tarjetas, jugadores, handicaps, resultados, tesorería, contabilidad, reportes y auditoría.
