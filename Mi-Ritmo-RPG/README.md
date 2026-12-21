# Mi Ritmo RPG

Agenda estudiantil gamificada. Proyecto de Introducción a la Inteligencia Artificial (IACD202).

## Demo en tu computadora

1. Copia estos archivos a una carpeta nueva y vacía. No copies tu base personal ni archivos .env.
2. En Windows, abre una terminal en esa carpeta y ejecuta `py -3 Mi_Ritmo.py`. Si tu equipo usa el comando `python`, ejecuta `python Mi_Ritmo.py`.
3. Abre la dirección que sale en la consola, normalmente http://127.0.0.1:18764/. Añade /perfil para ir al perfil. El servidor sigue activo mientras la terminal está abierta.
4. Crea «Repasar ecuaciones» a las 16:20 por 25 minutos. Revisa el planificador, inicia o pausa el temporizador y marca la misión como hecha para ver los XP y las monedas.
5. Para repetir la verificación automatizada en una carpeta temporal, ejecuta `py -3 verificar.py Mi_Ritmo.py`. No usa tu base personal ni una API externa.

## Uso personal

Cierra la aplicación antes de copiar tu archivo mi_ritmo.sqlite3. Guarda una copia de respaldo en otra carpeta. Si quieres probar la versión con tu historial, hazlo sobre una copia de tu base junto a Mi_Ritmo.py, exclusivamente en tu equipo. No subas la base, sus archivos auxiliares, fotos, copias ni archivos .env a GitHub.

La conexión 127.0.0.1 es local. Este paquete no habilita acceso por Internet ni instala una API. El modo de revisión sin clave usa reglas fijas y no lee el contenido de una foto. No uses el archivo como servidor público con tus datos personales.
