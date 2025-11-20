"""
Dynamic Wave Animation with Manim
==================================
Create beautiful wave animations with adjustable frequency and amplitude.

How to use:
1. Install manim: pip install manim
2. Run a scene: manim -pql wave_animation.py WaveScene
3. Adjust FREQUENCY and AMPLITUDE below to customize the wave
"""

from manim import *
import numpy as np

# ============================================
# PARAMETERS - Adjust these to change the wave
# ============================================
FREQUENCY = 2      # Number of wave cycles (higher = more waves)
AMPLITUDE = 1      # Height of the wave (higher = taller waves)
# ============================================


class WaveScene(Scene):
    """Static wave with customizable frequency and amplitude"""
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-2, 2, 0.5],
            x_length=10,
            y_length=6,
            axis_config={"color": BLUE_D},
            tips=False,
        )
        
        # Add axis labels (using Text to avoid LaTeX dependency)
        x_label = Text("x", font_size=24).next_to(axes.x_axis.get_end(), DOWN)
        y_label = Text("y", font_size=24).next_to(axes.y_axis.get_end(), LEFT)
        
        # Create the wave function
        def wave_func(x):
            return AMPLITUDE * np.sin(FREQUENCY * x)
        
        # Plot the wave
        wave = axes.plot(
            wave_func,
            color=YELLOW,
            x_range=[-4, 4],
        )
        
        # Create parameter text
        params_text = VGroup(
            Text(f"Frequency: {FREQUENCY}", font_size=24, color=WHITE),
            Text(f"Amplitude: {AMPLITUDE}", font_size=24, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(UL)
        
        # Add title
        title = Text("Wave Animation", font_size=36, color=TEAL).to_edge(UP)
        
        # Animations
        self.play(
            Create(axes),
            Write(x_label),
            Write(y_label),
            run_time=1.5
        )
        self.play(Write(title))
        self.play(Create(wave), run_time=2)
        self.play(FadeIn(params_text))
        self.wait(2)


class DynamicWave(Scene):
    """Animated wave showing frequency and amplitude changes"""
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            x_length=10,
            y_length=6,
            axis_config={"color": BLUE_D},
            tips=False,
        )
        
        # Add axis labels (using Text to avoid LaTeX dependency)
        x_label = Text("x", font_size=24).next_to(axes.x_axis.get_end(), DOWN)
        y_label = Text("y", font_size=24).next_to(axes.y_axis.get_end(), LEFT)
        
        # Title
        title = Text("Dynamic Wave Transformation", font_size=32, color=TEAL).to_edge(UP)
        
        # Create initial wave
        def wave_func(x, freq=1, amp=1):
            return amp * np.sin(freq * x)
        
        wave = axes.plot(
            lambda x: wave_func(x, FREQUENCY, AMPLITUDE),
            color=YELLOW,
            x_range=[-4, 4],
        )
        
        # Parameter display
        freq_tracker = ValueTracker(FREQUENCY)
        amp_tracker = ValueTracker(AMPLITUDE)
        
        params_text = always_redraw(lambda: VGroup(
            Text(f"Frequency: {freq_tracker.get_value():.1f}", font_size=24, color=WHITE),
            Text(f"Amplitude: {amp_tracker.get_value():.1f}", font_size=24, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(UL))
        
        # Setup scene
        self.play(
            Create(axes),
            Write(x_label),
            Write(y_label),
        )
        self.play(Write(title))
        self.play(Create(wave))
        self.add(params_text)
        self.wait()
        
        # Animation 1: Increase frequency
        new_wave = axes.plot(
            lambda x: wave_func(x, FREQUENCY * 2, AMPLITUDE),
            color=RED,
            x_range=[-4, 4],
        )
        self.play(
            Transform(wave, new_wave),
            freq_tracker.animate.set_value(FREQUENCY * 2),
            run_time=3
        )
        self.wait()
        
        # Animation 2: Increase amplitude
        new_wave = axes.plot(
            lambda x: wave_func(x, FREQUENCY * 2, AMPLITUDE * 1.5),
            color=GREEN,
            x_range=[-4, 4],
        )
        self.play(
            Transform(wave, new_wave),
            amp_tracker.animate.set_value(AMPLITUDE * 1.5),
            run_time=3
        )
        self.wait()
        
        # Animation 3: Return to original
        new_wave = axes.plot(
            lambda x: wave_func(x, FREQUENCY, AMPLITUDE),
            color=YELLOW,
            x_range=[-4, 4],
        )
        self.play(
            Transform(wave, new_wave),
            freq_tracker.animate.set_value(FREQUENCY),
            amp_tracker.animate.set_value(AMPLITUDE),
            run_time=3
        )
        self.wait(2)


class MovingWave(Scene):
    """Wave with phase animation - creates a moving wave effect"""
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-2, 2, 0.5],
            x_length=10,
            y_length=6,
            axis_config={"color": BLUE_D},
            tips=False,
        )
        
        # Add axis labels (using Text to avoid LaTeX dependency)
        x_label = Text("x", font_size=24).next_to(axes.x_axis.get_end(), DOWN)
        y_label = Text("y", font_size=24).next_to(axes.y_axis.get_end(), LEFT)
        title = Text("Moving Wave", font_size=36, color=TEAL).to_edge(UP)
        
        # Phase tracker for animation
        phase = ValueTracker(0)
        
        # Create wave that updates with phase
        wave = always_redraw(lambda: axes.plot(
            lambda x: AMPLITUDE * np.sin(FREQUENCY * x + phase.get_value()),
            color=PURPLE,
            x_range=[-4, 4],
        ))
        
        # Setup
        self.play(
            Create(axes),
            Write(x_label),
            Write(y_label),
        )
        self.play(Write(title))
        self.add(wave)
        
        # Animate the wave moving
        self.play(
            phase.animate.set_value(4 * PI),
            run_time=8,
            rate_func=linear
        )
        self.wait()


class MultiWave(Scene):
    """Multiple waves with different frequencies and colors"""
    
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-3, 3, 1],
            x_length=10,
            y_length=6,
            axis_config={"color": BLUE_D},
            tips=False,
        )
        
        # Add axis labels (using Text to avoid LaTeX dependency)
        x_label = Text("x", font_size=24).next_to(axes.x_axis.get_end(), DOWN)
        y_label = Text("y", font_size=24).next_to(axes.y_axis.get_end(), LEFT)
        title = Text("Multiple Waves", font_size=36, color=TEAL).to_edge(UP)
        
        # Create multiple waves with different frequencies
        wave1 = axes.plot(
            lambda x: AMPLITUDE * np.sin(FREQUENCY * x),
            color=YELLOW,
            x_range=[-4, 4],
        )
        
        wave2 = axes.plot(
            lambda x: AMPLITUDE * 0.7 * np.sin(FREQUENCY * 2 * x),
            color=RED,
            x_range=[-4, 4],
        )
        
        wave3 = axes.plot(
            lambda x: AMPLITUDE * 0.5 * np.sin(FREQUENCY * 3 * x),
            color=BLUE,
            x_range=[-4, 4],
        )
        
        # Legend
        legend = VGroup(
            VGroup(Line(LEFT * 0.3, RIGHT * 0.3, color=YELLOW), Text(f"f = {FREQUENCY}", font_size=20)),
            VGroup(Line(LEFT * 0.3, RIGHT * 0.3, color=RED), Text(f"f = {FREQUENCY * 2}", font_size=20)),
            VGroup(Line(LEFT * 0.3, RIGHT * 0.3, color=BLUE), Text(f"f = {FREQUENCY * 3}", font_size=20)),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        
        for item in legend:
            item[0].next_to(item[1], LEFT, buff=0.2)
        
        legend.to_corner(UR)
        
        # Animations
        self.play(
            Create(axes),
            Write(x_label),
            Write(y_label),
        )
        self.play(Write(title))
        self.play(Create(wave1))
        self.play(Create(wave2))
        self.play(Create(wave3))
        self.play(FadeIn(legend))
        self.wait(2)
