---
titulo: Política de seguridad de la información
subtitulo: Medidas mínimas de una consultora pequeña
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR. La empresa aún no está constituida: nada de esto describe una operación en marcha.
---

> [!LEGAL]
> Documento de trabajo, no asesoramiento jurídico. Revisarlo con un profesional y actualizarlo con los datos y proveedores reales antes de aplicarlo.

## 1. Objetivo y alcance

Proteger la información propia y de clientes. Se aplica a toda persona que trabaje para Nodavecta, incluidos colaboradores externos. Responsable de seguridad: [NOMBRE].

## 2. Principios

- Menos datos: no se pide ni se guarda lo que no hace falta.
- Menos permisos: cada acceso, el mínimo y con caducidad.
- Datos ficticios por defecto en desarrollo y demostraciones.
- Lo irreversible lo decide una persona.
- Si no está probada la restauración, no hay copia de seguridad.

## 3. Clasificación

| Nivel de protección | Ejemplos | Trato |
|---|---|---|
| Público | Web, artículos | Libre |
| Interno | Métodos, precios en borrador | Solo equipo |
| Cliente | Procesos, documentos, datos personales | Espacio separado por cliente, cifrado y sin terceros no autorizados |
| Secreto | Credenciales, claves API | Solo gestor de secretos |

## 4. Equipos y red

- Disco cifrado, bloqueo automático a los [5] minutos y actualizaciones automáticas.
- Antimalware activo y usuario sin privilegios de administrador para el trabajo diario.
- Sin datos de clientes en equipos personales compartidos ni en memorias USB.
- En redes públicas, VPN o datos móviles.

## 5. Proveedores

Antes de usar un servicio con datos de clientes: contrato de encargo o condiciones de tratamiento, ubicación, garantías de transferencia, política de entrenamiento de IA, autenticación multifactor, exportación y borrado. Se anota en el registro de tratamiento.

## 6. Desarrollo y entrega

- Control de versiones; ningún secreto en el repositorio.
- Pruebas separadas de producción.
- Registro de ejecuciones con identificadores, no con contenidos sensibles.
- Idempotencia y reintentos acotados para no duplicar operaciones.
- Plan de reversión antes de activar.

## 7. Copias de seguridad

| Qué | Frecuencia | Dónde | Prueba de restauración |
|---|---|---|---|
| Repositorios | En cada cambio | Remoto privado [PROVEEDOR] | Trimestral |
| Documentos y contratos | Diaria | [SERVICIO] y copia aparte | Trimestral |
| Flujos de clientes | Tras cada entrega | Exportación versionada | En cada entrega mayor |

## 8. Incidentes, formación y revisión

Todo incidente o sospecha se comunica de inmediato a [NOMBRE] y sigue el procedimiento de respuesta a brechas. Formación al incorporarse y una vez al año (suplantación, contraseñas, IA). Esta política se revisa cada [12] meses y tras cada incidente.

## Recursos

- INCIBE, línea de ayuda en ciberseguridad 017 y [recursos para empresas](https://www.incibe.es/empresas).
