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


# Tutorial 1: 

class FirstExample(Scene):
    def construct(self):
        # Create a blue circle: 
        blue_circle = Circle(color = BLUE, fill_opacity = 0.5)
        # create a yellow square: 
        yellow_square = Square(color = YELLOW, fill_opacity = 0.5)
        blue_circle.next_to(yellow_square, RIGHT, buff = 0.5)
        self.add(blue_circle, yellow_square)
        # to animate them, I can simply use the play command.

        self.play(Create(blue_circle), Create(yellow_square))