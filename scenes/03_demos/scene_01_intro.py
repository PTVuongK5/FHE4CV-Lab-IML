from manim import *

class IntroPrivacy(Scene):
    def construct(self):
        # self.add_sound("assets/audio/03_demos/act3_scene01.mp3")
        title = Text("Why Privacy-Preserving Vision?", font_size=40).to_edge(UP)
        self.play(Write(title))

        domains = VGroup(
            Text("Healthcare"), Text("Banking"), Text("Smart City")
        ).arrange(RIGHT, buff=1.5).shift(UP)
        self.play(FadeIn(domains, lag_ratio=0.3))

        hacker = Text("Hacker Intercepts / Privacy Leak!", color=RED).shift(DOWN * 1.5)
        self.play(Write(hacker), Indicate(domains, color=RED))
        self.wait(2)