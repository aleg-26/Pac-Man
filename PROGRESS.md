# Progreso de desarrollo — Pac-Man

> Fuente de verdad del avance del proyecto. Antes de retomar el trabajo, revisar qué está marcado `[x]`. Al terminar y verificar una tarea, marcarla aquí.

## Etapa 1: Esqueleto y loop principal
- [x] main.py, settings.py, resources.py, state_manager.py
- [x] Menú principal mínimo (abre/cierra ventana)

## Etapa 2: Motor de laberinto
- [x] tile_types.py, maze.py, classic_layout.py
- [x] Dibujo de paredes/pellets y validación de colisiones

## Etapa 3: Pac-Man jugable
- [x] Movimiento en grid + input con buffer de dirección
- [x] Comer pellets, túneles (wrap-around)
- [x] Puntaje y HUD

## Etapa 4: Fantasmas e IA
- [x] ghost.py base (scatter/chase/frightened/eaten) + pathfinding.py
- [x] Blinky, Pinky, Inky, Clyde con su target_tile propio
- [x] Colisión con Pac-Man y power pellets

## Etapa 5: Niveles, vidas y fin de partida
- [x] level_manager.py (velocidad/frightened por nivel)
- [x] Fruta bonus y vidas
- [x] GameOverState / VictoryState

## Etapa 6: Sistema de temas (arquitectura)
- [x] theme.py, theme_registry.py
- [x] Maze/Pacman/Ghost/HUD leen del tema activo (Classic)

## Etapa 7: Temas Playa, Halloween y Navidad
- [x] Laberintos beach/halloween/christmas (validados con flood-fill)
- [x] theme_config y assets por tema
- [x] ThemeSelectState con las 4 opciones

## Etapa 8: Audio por tema
- [x] sound_manager.py con overrides por tema

## Etapa 9: Pulido de UI/UX
- [x] Animaciones de Pac-Man y fantasmas
- [x] Transiciones de nivel y pausa

## Etapa 10: Empaquetado a .exe
- [x] icon.ico y build.spec (PacMan.spec)
- [x] Generar dist/PacMan.exe y probar en limpio

## Etapa 11: Usuarios y ranking (agregado post-lanzamiento)
- [x] leaderboard.py: guarda top 10 puntajes en %APPDATA%\PacMan\scores.json
- [x] NameEntryState: captura de nombre de jugador (recuerda el ultimo usado)
- [x] RankingState: pantalla de ranking accesible desde el menu y desde Game Over/Victoria (tecla R)
- [x] GameplayState guarda el puntaje final al perder todas las vidas o ganar

## Etapa 12: Conexion a Supabase (ranking global en la nube)
- [x] Proyecto Supabase "Pac Man" (bkytwvvhbqogepcyztbq, region us-east-1)
- [x] Tabla public.scores (player_name, score, theme, level, created_at) con RLS: lectura/insercion publica validada por constraints
- [x] game/core/leaderboard.py reescrito: submit_score/fetch_top_scores via REST (urllib, sin dependencias nuevas), usa la publishable key del proyecto
- [x] Envio y consulta de puntaje corren en un hilo en segundo plano (no congelan el juego); GameOver/Victoria muestran "Guardando..."/"Guardado"/"Sin conexion"
- [x] RankingState ahora es el ranking global (todos los jugadores que corran el .exe), con estado de carga y offline
- [x] Probado end-to-end contra el proyecto real (insercion + lectura), datos de prueba eliminados de la tabla
- [x] Recompilado dist/PacMan.exe y verificado que corre

Notas:
- Sin internet: el juego sigue funcionando, pero el puntaje no se guarda ni el ranking se puede consultar (mensaje "Sin conexion a internet" en pantalla).
- El nombre de usuario sigue recordandose localmente (%APPDATA%\PacMan\settings.json); el ranking de puntajes ahora vive en Supabase, no en el archivo local.
- Credenciales usadas en el cliente: URL del proyecto + publishable/anon key (diseñadas para exponerse en apps cliente; el acceso real esta controlado por las policies de RLS en la tabla).
