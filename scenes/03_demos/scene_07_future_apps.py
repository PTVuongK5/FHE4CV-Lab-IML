from manim import *

class FutureApplications(Scene):
    def construct(self):
        # self.add_sound("assets/audio/03_demos/act3_scene07.mp3")
        
        title = Text("Future of Privacy-Preserving Vision", font_size=40).shift(UP * 3)
        self.play(Write(title))
        
        # 1. Các lĩnh vực ứng dụng
        apps = VGroup(
            Text("Healthcare & Medical AI", font_size=32, color=BLUE),
            Text("Smart Cities & Surveillance", font_size=32, color=GREEN),
            Text("Secure Cloud Biometrics", font_size=32, color=YELLOW),
            Text("Defense & Military", font_size=32, color=RED)
        ).arrange(DOWN, buff=0.8)
        
        # Hiển thị lần lượt từng lĩnh vực
        for app in apps:
            self.play(FadeIn(app, shift=UP*0.5))
            self.wait(0.5)
            
        # 2. Thông điệp kết thúc
        self.play(FadeOut(apps))
        
        closing = Text("The Future is Secure.", font_size=48, color=WHITE)
        thanks = Text("Thank you for watching!", font_size=24, color=GRAY).next_to(closing, DOWN, buff=1)
        
        self.play(Write(closing))
        self.play(FadeIn(thanks))
        self.wait(3)