# Dynamic Wave Animation with Manim

Create beautiful, customizable wave animations using Manim (Mathematical Animation Engine).

## Features

- 🌊 **Adjustable Parameters**: Easily change wave frequency and amplitude
- 🎨 **Multiple Scenes**: Static waves, dynamic transformations, moving waves, and multi-wave displays
- 📊 **Visual Clarity**: Clear axes, labels, and parameter displays
- 🎬 **Smooth Animations**: Professional-quality wave transformations

## Installation

First, install Manim:

```bash
pip install manim
```

> **Note**: Manim requires Python 3.8 or higher and has several system dependencies. For detailed installation instructions, visit [Manim's official documentation](https://docs.manim.community/en/stable/installation.html).

## Usage

### Quick Start

Render any scene with this command format:

```bash
manim -pql wave_animation.py SceneName
```

- `-p`: Preview the animation after rendering
- `-q`: Quality setting (`l` = low, `m` = medium, `h` = high)

### Available Scenes

#### 1. WaveScene
Basic wave with customizable frequency and amplitude.

```bash
manim -pql wave_animation.py WaveScene
```

#### 2. DynamicWave
Animated wave showing smooth frequency and amplitude transformations.

```bash
manim -pql wave_animation.py DynamicWave
```

#### 3. MovingWave
Wave with phase animation creating a moving wave effect.

```bash
manim -pql wave_animation.py MovingWave
```

#### 4. MultiWave
Display multiple waves with different frequencies simultaneously.

```bash
manim -pql wave_animation.py MultiWave
```

### Customizing Wave Parameters

Open `wave_animation.py` and modify the parameters at the top of the file:

```python
# ============================================
# PARAMETERS - Adjust these to change the wave
# ============================================
FREQUENCY = 2      # Number of wave cycles (higher = more waves)
AMPLITUDE = 1      # Height of the wave (higher = taller waves)
# ============================================
```

**Examples:**
- `FREQUENCY = 1, AMPLITUDE = 1` → Gentle, single wave
- `FREQUENCY = 4, AMPLITUDE = 2` → Multiple tall waves
- `FREQUENCY = 0.5, AMPLITUDE = 0.5` → Slow, small wave

### Quality Settings

For different quality outputs:

```bash
# Low quality (fast, for testing)
manim -pql wave_animation.py WaveScene

# Medium quality
manim -pqm wave_animation.py WaveScene

# High quality (production)
manim -pqh wave_animation.py WaveScene

# 4K quality
manim -pqk wave_animation.py WaveScene
```

## Output

Rendered videos are saved to:
```
media/videos/wave_animation/[quality]/[SceneName].mp4
```

## Tips

1. **Start with low quality** (`-ql`) when testing to save time
2. **Experiment with parameters** - try extreme values to see different effects
3. **Combine scenes** - modify the code to create custom sequences
4. **Change colors** - edit the `color=` parameters in the code (e.g., `YELLOW`, `RED`, `BLUE`)

## Troubleshooting

- **Command not found**: Make sure Manim is installed and in your PATH
- **Import errors**: Ensure you have the latest version: `pip install --upgrade manim`
- **Slow rendering**: Use lower quality settings (`-ql`) during testing

## Learn More

- [Manim Documentation](https://docs.manim.community/)
- [Manim Tutorial](https://docs.manim.community/en/stable/tutorials.html)
- [Example Gallery](https://docs.manim.community/en/stable/examples.html)

---

**Enjoy creating wave animations! 🌊**
