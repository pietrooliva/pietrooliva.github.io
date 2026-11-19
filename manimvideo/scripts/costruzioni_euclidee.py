
from manim import *
import numpy as np

# ==========================================
# COSTRUZIONI EUCLIDEE
# Manim Community v0.22.0
# ==========================================

config.background_color = "#101827"


class CostruzioniEuclidee(Scene):

    def construct(self):

        self.introduzione()
        self.punto_medio()
        self.triangolo_equilatero()
        self.conclusione_provvisoria()

    # ======================================
    # STRUMENTI GRAFICI
    # ======================================

    def punto(self, posizione, nome=None):

        p = Dot(
            posizione,
            radius=0.055,
            color=YELLOW
        )

        if nome is None:
            return VGroup(p)

        etichetta = MathTex(
            nome,
            font_size=30
        ).next_to(p, DOWN, buff=0.15)

        return VGroup(p, etichetta)

    def segmento(self, A, B, colore=WHITE):

        return Line(
            A,
            B,
            color=colore,
            stroke_width=4
        )

    def circonferenza(
        self,
        centro,
        raggio,
        colore=BLUE
    ):

        return Circle(
            radius=raggio,
            color=colore,
            stroke_width=2.5
        ).move_to(centro)

    def titolo(self, testo):

        titolo = Text(
            testo,
            font_size=34,
            color=WHITE
        )

        titolo.to_edge(UP)

        return titolo

    def istruzione(self, testo):

        t = Text(
            testo,
            font_size=23,
            color=GRAY_A
        )

        t.to_edge(DOWN)

        return t

    def mostra_istruzione(self, testo):

        nuova = self.istruzione(testo)

        if hasattr(self, "istruzione_attuale"):
            self.play(
                ReplacementTransform(
                    self.istruzione_attuale,
                    nuova
                ),
                run_time=0.5
            )
        else:
            self.play(FadeIn(nuova))

        self.istruzione_attuale = nuova

    def pulisci(self):

        self.play(
            *[
                FadeOut(m)
                for m in list(self.mobjects)
            ],
            run_time=0.8
        )

        if hasattr(self, "istruzione_attuale"):
            del self.istruzione_attuale

    # ======================================
    # INTRODUZIONE
    # ======================================

    def introduzione(self):

        titolo = Text(
            "EUCLIDEAN CONSTRUCTIONS",
            font_size=42,
            color=BLUE_B
        )

        sottotitolo = Text(
            "Straightedge and Compass",
            font_size=29
        )

        sottotitolo.next_to(
            titolo,
            DOWN,
            buff=0.4
        )

        gruppo = VGroup(
            titolo,
            sottotitolo
        )

        self.play(
            Write(titolo),
            run_time=2
        )

        self.play(
            FadeIn(sottotitolo),
            run_time=1
        )

        self.wait(2)

        self.play(
            FadeOut(gruppo)
        )

    # ======================================
    # 1. PUNTO MEDIO
    # ======================================

    def punto_medio(self):

        titolo = self.titolo(
            "1. Midpoint of a Segment"
        )

        self.play(Write(titolo))

        A = np.array([-2.0, 0.0, 0.0])
        B = np.array([ 2.0, 0.0, 0.0])

        AB = self.segmento(A, B)

        puntoA = self.punto(A, "A")
        puntoB = self.punto(B, "B")

        self.mostra_istruzione(
            "Step 1: Draw segment AB"
        )

        self.play(
            Create(AB),
            FadeIn(puntoA),
            FadeIn(puntoB),
            run_time=2
        )

        self.wait(1)

        # Il raggio deve essere maggiore
        # della metà del segmento AB.

        raggio = 2.8

        cA = self.circonferenza(
            A,
            raggio,
            BLUE
        )

        self.mostra_istruzione(
            "Step 2: Draw an arc centered at A"
        )

        self.play(
            Create(cA),
            run_time=2
        )

        self.wait(0.5)

        cB = self.circonferenza(
            B,
            raggio,
            GREEN
        )

        self.mostra_istruzione(
            "Step 3: Use the same radius from B"
        )

        self.play(
            Create(cB),
            run_time=2
        )

        self.wait(0.5)

        # Intersezioni delle due circonferenze.
        #
        # I centri distano d=4.
        #
        # Per due circonferenze di uguale
        # raggio r, le intersezioni hanno:
        #
        # x = 0
        # y = +/- sqrt(r^2-(d/2)^2)

        d = np.linalg.norm(B-A)

        h = np.sqrt(
            raggio**2 - (d/2)**2
        )

        P = np.array([0.0, h, 0.0])
        Q = np.array([0.0,-h, 0.0])

        puntoP = self.punto(P, "P")
        puntoQ = self.punto(Q, "Q")

        self.mostra_istruzione(
            "Step 4: Mark the two intersections"
        )

        self.play(
            FadeIn(puntoP),
            FadeIn(puntoQ)
        )

        self.wait(1)

        # La retta PQ è l'asse di AB.

        asse = DashedLine(
            P,
            Q,
            color=YELLOW,
            stroke_width=3
        )

        self.mostra_istruzione(
            "Step 5: Draw line PQ"
        )

        self.play(
            Create(asse),
            run_time=2
        )

        self.wait(1)

        # Punto medio

        M = (A+B)/2

        puntoM = Dot(
            M,
            radius=0.085,
            color=RED
        )

        labelM = MathTex(
            "M",
            font_size=32,
            color=RED
        ).next_to(
            puntoM,
            DOWN,
            buff=0.18
        )

        self.mostra_istruzione(
            "M is the midpoint of AB"
        )

        self.play(
            FadeIn(puntoM),
            Write(labelM)
        )

        self.wait(1)

        # Evidenziazione AM = MB

        AM = self.segmento(
            A,
            M,
            YELLOW
        )

        MB = self.segmento(
            M,
            B,
            YELLOW
        )

        self.play(
            Create(AM),
            Create(MB)
        )

        formula = MathTex(
            "AM=MB",
            font_size=40,
            color=YELLOW
        )

        formula.move_to(
            np.array([0,-2.2,0])
        )

        self.play(
            Write(formula)
        )

        self.wait(2)

        self.pulisci()

    # ======================================
    # 2. TRIANGOLO EQUILATERO
    # ======================================

    def triangolo_equilatero(self):

        titolo = self.titolo(
            "2. Equilateral Triangle"
        )

        self.play(Write(titolo))

        A = np.array([-2.0,-1.0,0.0])
        B = np.array([ 2.0,-1.0,0.0])

        lunghezza = np.linalg.norm(B-A)

        AB = self.segmento(A,B)

        puntoA = self.punto(A,"A")
        puntoB = self.punto(B,"B")

        self.mostra_istruzione(
            "Step 1: Draw segment AB"
        )

        self.play(
            Create(AB),
            FadeIn(puntoA),
            FadeIn(puntoB),
            run_time=2
        )

        self.wait(0.5)

        # Circonferenza centrata in A
        # con raggio AB.

        cA = self.circonferenza(
            A,
            lunghezza,
            BLUE
        )

        self.mostra_istruzione(
            "Step 2: Circle centered at A, radius AB"
        )

        self.play(
            Create(cA),
            run_time=2
        )

        self.wait(0.5)

        # Circonferenza centrata in B
        # con lo stesso raggio.

        cB = self.circonferenza(
            B,
            lunghezza,
            GREEN
        )

        self.mostra_istruzione(
            "Step 3: Circle centered at B, radius BA"
        )

        self.play(
            Create(cB),
            run_time=2
        )

        self.wait(0.5)

        # Intersezione superiore.
        #
        # Il triangolo è equilatero
        # per costruzione.

        altezza = np.sqrt(3)/2 * lunghezza

        C = np.array([
            (A[0]+B[0])/2,
            A[1]+altezza,
            0.0
        ])

        puntoC = self.punto(C,"C")

        self.mostra_istruzione(
            "Step 4: Mark intersection C"
        )

        self.play(
            FadeIn(puntoC)
        )

        self.wait(0.5)

        AC = self.segmento(
            A,
            C,
            YELLOW
        )

        BC = self.segmento(
            B,
            C,
            YELLOW
        )

        self.mostra_istruzione(
            "Step 5: Join A to C and B to C"
        )

        self.play(
            Create(AC),
            Create(BC),
            run_time=2
        )

        self.wait(1)

        formula = MathTex(
            "AB=BC=CA",
            font_size=38,
            color=YELLOW
        )

        formula.move_to(
            np.array([0,-2.5,0])
        )

        self.play(
            Write(formula)
        )

        self.wait(2)

        self.pulisci()

    # ======================================
    # FINE DEL PRIMO MODULO
    # ======================================

    def conclusione_provvisoria(self):

        testo = Text(
            "Euclidean Constructions",
            font_size=38,
            color=BLUE_B
        )

        sottotitolo = Text(
            "Midpoint and Equilateral Triangle",
            font_size=24
        ).next_to(
            testo,
            DOWN,
            buff=0.4
        )

        self.play(
            Write(testo),
            FadeIn(sottotitolo)
        )

        self.wait(2)

