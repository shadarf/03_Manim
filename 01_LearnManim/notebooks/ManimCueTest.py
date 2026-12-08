from manim import *
config.media_width = "80%"
config.verbosity = "WARNING"


class Example1(Scene):
    def construct(self):
        # Create a square
        square = Square()
        # Display the square on the screen
        self.play(Create(square))
        # Wait for 1 second
        self.wait(1)
        # Rotate the square by 45 degrees
        self.play(Rotate(square, angle=PI/4))
        # Wait for 1 second
        self.wait(1)