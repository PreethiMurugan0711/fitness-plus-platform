---
name: Peak Performance Narrative
colors:
  surface: '#f8f9fa'
  surface-dim: '#d9dadb'
  surface-bright: '#f8f9fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f4f5'
  surface-container: '#edeeef'
  surface-container-high: '#e7e8e9'
  surface-container-highest: '#e1e3e4'
  on-surface: '#191c1d'
  on-surface-variant: '#3d4a42'
  inverse-surface: '#2e3132'
  inverse-on-surface: '#f0f1f2'
  outline: '#6d7a72'
  outline-variant: '#bccac0'
  surface-tint: '#006c4a'
  primary: '#006948'
  on-primary: '#ffffff'
  primary-container: '#00855d'
  on-primary-container: '#f5fff7'
  inverse-primary: '#68dba9'
  secondary: '#006780'
  on-secondary: '#ffffff'
  secondary-container: '#76dcff'
  on-secondary-container: '#006077'
  tertiary: '#525d6c'
  on-tertiary: '#ffffff'
  tertiary-container: '#6b7586'
  on-tertiary-container: '#fdfcff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#85f8c4'
  primary-fixed-dim: '#68dba9'
  on-primary-fixed: '#002114'
  on-primary-fixed-variant: '#005137'
  secondary-fixed: '#b7eaff'
  secondary-fixed-dim: '#6cd3f7'
  on-secondary-fixed: '#001f28'
  on-secondary-fixed-variant: '#004e61'
  tertiary-fixed: '#d9e3f6'
  tertiary-fixed-dim: '#bdc7d9'
  on-tertiary-fixed: '#121c2a'
  on-tertiary-fixed-variant: '#3d4756'
  background: '#f8f9fa'
  on-background: '#191c1d'
  surface-variant: '#e1e3e4'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '800'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: 0.05em
  timer-display:
    fontFamily: Inter
    fontSize: 64px
    fontWeight: '800'
    lineHeight: 64px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 8px
  container-margin: 24px
  gutter: 16px
  section-gap: 48px
  card-padding: 20px
---

## Brand & Style

The design system is engineered for a premium fitness experience that balances high-energy motivation with professional clarity. It utilizes a **Corporate Modern** foundation infused with **Minimalist** airy layouts and **Tactile** depth. The aesthetic is designed to feel "active yet disciplined," avoiding the cluttered chaos of traditional gym apps in favor of a clean, performance-oriented sanctuary.

The visual narrative prioritizes:
- **Kinetic Energy:** Expressed through vibrant emerald accents and bold typography.
- **Structural Trust:** Grounded in a rigorous grid and professional sans-serif type.
- **Friendly Guidance:** Achieved through oversized radii and approachable, soft-surfaced cards.

## Colors

The palette is anchored by **Emerald Green**, chosen to represent growth, vitality, and high-performance endurance. 

- **Primary Emerald (#059669):** Used for primary actions, progress indicators, and active states.
- **Secondary Blue-Green (#0891b2):** Used for secondary data visualizations, category tags, and supplementary interactive elements.
- **Background & Surface:** A crisp white (#ffffff) is used for cards to "pop" against the off-white (#f9fafb) global background, creating a clear sense of content hierarchy.
- **Typography:** Dark charcoal (#1f2937) ensures AA/AAA accessibility and provides a sophisticated contrast that feels softer than pure black.

## Typography

This design system utilizes **Inter** exclusively to maintain a highly functional, systematic, and modern aesthetic. 

- **Headlines:** Use heavy weights (700-800) with slight negative letter-spacing to create a sense of impact and urgency.
- **Tabular Numerals:** Crucial for timers and rep counts to prevent layout jitter during active countdowns.
- **Labels:** Use uppercase with increased tracking for clear categorization of muscle groups or difficulty levels.

## Layout & Spacing

The layout follows a **Fluid-Responsive Grid** model with a mobile-first philosophy.

- **Mobile (Default):** 4-column grid. Uses a bottom-tab navigation bar for high reachability during workouts.
- **Tablet/Desktop:** 12-column grid. Sidebar navigation replaces the bottom bar.
- **Rhythm:** An 8px linear scale governs all spacing. Generous vertical breathing room (section-gap) is prioritized to reduce cognitive load during high-intensity sessions.

## Elevation & Depth

Visual hierarchy is established through **Ambient Shadows** and **Tonal Layering**. 

- **Level 0 (Background):** #f9fafb.
- **Level 1 (Cards):** #ffffff with a soft, diffused shadow: `0px 4px 20px rgba(31, 41, 55, 0.08)`.
- **Level 2 (Interactive/Hover):** Enhanced shadow for depth: `0px 10px 30px rgba(31, 41, 55, 0.12)`.
- **Active State:** Elements may scale slightly (1.02x) rather than just changing color to provide tactile feedback.

## Shapes

The design system adopts a **Rounded** shape language to evoke friendliness and safety.

- **Standard Elements:** 0.5rem (8px) for buttons and inputs.
- **Containers/Cards:** Use `rounded-xl` (1.5rem / 24px) for major workout and exercise cards to create a distinct, premium hardware-like feel.
- **Interactive Pill:** 100px (fully rounded) for status tags, progress bars, and floating action buttons.

## Components

### Buttons
- **Primary:** Solid Emerald (#059669) with white text. High-contrast, bold weight.
- **Secondary:** Outline style with 2px stroke in Emerald or Ghost style for less prominent actions.
- **Action Large:** 64px height, full-width on mobile, utilized for "Start Workout" or "Finish Set."

### Cards
- **Workout Cards:** Feature a 16:9 image area at the top with a gradient overlay for text legibility. Rounded corners are applied to the parent container.
- **Stats Cards:** Minimalist white surfaces focusing on "Display-LG" typography for metrics (e.g., BPM, Calories).

### Forms & Feedback
- **Radio Cards:** Large, selectable tiles for goal selection (e.g., "Weight Loss," "Muscle Gain") featuring an icon and descriptive text.
- **Progress Bars:** 12px height, fully rounded track (#e5e7eb) with an Emerald fill.
- **Heatmaps:** GitHub-style activity squares using a monochromatic scale of Emerald (100-900).

### Specialized Elements
- **Timers:** Centered, tabular-num font style. Use Secondary Blue-Green for "Rest" phases and Primary Emerald for "Work" phases.
- **Badges:** Circular or hexagonal shapes with metallic gradients (Gold, Silver, Bronze) and subtle inner-glows to signify achievement levels.