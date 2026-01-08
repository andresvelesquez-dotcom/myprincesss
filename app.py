from flask import Flask, render_template_string
import math
import json

app = Flask(__name__)

@app.route("/")
def home():
    puntos = []

    # Fórmula del corazón (adaptada de tu turtle)
    for i in range(600):
        k = i / 20
        x = 15 * math.sin(k) ** 3
        y = (
            12 * math.cos(k)
            - 5 * math.cos(2 * k)
            - 2 * math.cos(3 * k)
            - math.cos(4 * k)
        )
        puntos.append([x * 10, y * 10])

    return render_template_string("""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Te Amo 💖</title>
<style>
    body {
        margin: 0;
        background: black;
        overflow: hidden;
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
    }

    canvas {
        position: absolute;
    }

    h1 {
        position: relative;
        color: #ff4fd8;
        font-size: 80px;
        font-family: Arial, sans-serif;
        text-shadow:
            0 0 10px #ff4fd8,
            0 0 20px #ff4fd8,
            0 0 40px #ff4fd8;
        animation: latido 1.5s infinite;
        z-index: 10;
    }

    @keyframes latido {
        0% { transform: scale(1); }
        50% { transform: scale(1.15); }
        100% { transform: scale(1); }
    }
</style>
</head>
<body>

<canvas id="heart" width="600" height="600"></canvas>
<h1>Te amo 💖</h1>

<script>
    const canvas = document.getElementById("heart");
    const ctx = canvas.getContext("2d");

    ctx.translate(300, 300);
    ctx.strokeStyle = "hotpink";
    ctx.lineWidth = 2;

    const puntos = {{ puntos | safe }};
    let i = 0;

    function dibujar() {
        if (i === 0) {
            ctx.beginPath();
            ctx.moveTo(puntos[0][0], -puntos[0][1]);
        }

        if (i < puntos.length) {
            ctx.lineTo(puntos[i][0], -puntos[i][1]);
            ctx.stroke();
            i++;
            requestAnimationFrame(dibujar);
        }
    }

    dibujar();
</script>

</body>
</html>
""", puntos=json.dumps(puntos))

if __name__ == "__main__":
    app.run()
