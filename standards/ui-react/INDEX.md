# UI React

Selección inicial de librerías candidatas. Todas permanecen en estado
`proposed` hasta validar que encajan con los proyectos reales.

## Candidatos

| Área | Herramienta | Repositorio | Estado |
| --- | --- | --- | --- |
| Componentes | shadcn/ui | https://github.com/shadcn-ui/ui | proposed |
| Primitivas accesibles | Radix UI | https://github.com/radix-ui/primitives | proposed |
| Estilos | Tailwind CSS | https://github.com/tailwindlabs/tailwindcss | proposed |
| Iconos | Lucide | https://github.com/lucide-icons/lucide | proposed |
| Animación | Motion | https://github.com/motiondivision/motion | proposed |
| Formularios | React Hook Form | https://github.com/react-hook-form/react-hook-form | proposed |
| Esquemas | Zod | https://github.com/colinhacks/zod | proposed |

## Propuesta de combinación

shadcn/ui aporta código editable; Radix aporta comportamiento accesible;
Tailwind compone estilos; Lucide cubre iconografía; Motion se reserva para
interacciones que necesiten animación; React Hook Form y Zod cubren formularios
y validación.

La combinación no debe instalarse completa automáticamente. El perfil
`react-web` instala la skill que guía la selección, mientras las dependencias
se agregan al proyecto solo cuando una funcionalidad las requiere.

## Criterios de evaluación

- Accesibilidad por defecto.
- Compatibilidad con React y TypeScript.
- Capacidad de personalización sin luchar contra abstracciones cerradas.
- Tamaño y complejidad añadidos según uso real.
- Mantenimiento, documentación y estabilidad del proyecto.
- Ausencia de solapamientos innecesarios.
