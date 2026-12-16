from manim import *

class Derivatives(Scene):
    def construct(self):
        ax=Axes(
            x_range=(-2,10,2),
            y_range=(-10,-2,4),
            x_axis_config={
                "include_numbers": True,
                "include_tip": False,
                "label_constructor": MathTypst,
                
                
            },
            y_axis_config={
                "include_numbers": True,
                "include_tip": False,
                "label_constructor": MathTypst,
            }
        )
        self.add(ax)