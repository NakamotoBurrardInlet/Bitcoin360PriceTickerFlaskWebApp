import json
from flask import Flask, render_template_string

app = Flask(__name__)

# --- Content Briefing Generated Using Specified Keywords ---
# This briefing integrates the requested terms: HISTORY, NAVIGATION, PREDICTION, 37TRILLION, 1MILLION-7HUNDREDTHOUSAND.
BITCOIN_BRIEFING = """
Bitcoin, as the foundational layer of digital finance, embodies a profound technological leap. Its immutable ledger provides a perfect **HISTORY** of value transfer, allowing us to **NAVIGATION** the complex landscape of future monetary systems. The protocol’s fixed scarcity and predictable issuance schedule offer a mechanism for accurate global economic **PREDICTION**. We stand at the precipice of recognizing its total market impact, which is projected to intersect with global liquidity reserves, potentially reaching a valuation epoch exceeding **37TRILLION**. The journey of this asset—from its humble genesis to milestones like the $\$**1MILLION-7HUNDREDTHOUSAND** price target—is not merely financial speculation, but a cryptographic blueprint for decentralized governance and ultimate financial sovereignty.
"""

# --- Intelligent Bitcoin Phrases and Summaries ---
BITCOIN_PHRASES = [
    "Digital Scarcity defines the ultimate store of value.",
    "The network effect of decentralized trust is the 21st century's most powerful economic force.",
    "Time Chain validation renders fiat instability obsolete.",
    "Proof-of-Work: Energy channeled into irreversible, transparent truth.",
    "The Halving is the algorithmic heartbeat of global monetary deflation."
]

@app.route('/')
def index():
    """
    Renders the single-page Bitcoin web application.
    The HTML includes Three.js for the dynamic 3D background and Tailwind CSS for styling.
    """
    
    # Passing the content to the template
    content = {
        'briefing': BITCOIN_BRIEFING,
        'phrases': BITCOIN_PHRASES,
    }

    # The entire front-end application is contained within this single HTML string.
    # It uses Three.js for the dynamic, rotational background effect.
    html_template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>360 Bitcoin Nexus | High-Level Protocol Analysis</title>
        <!-- Load Tailwind CSS -->
        <script src="https://cdn.tailwindcss.com"></script>
        <!-- Load Three.js -->
        <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
        
        <script>
            // Set Tailwind Configuration
            tailwind.config = {
                theme: {
                    extend: {
                        colors: {
                            'bitcoin-gold': '#ff9900',
                            'nexus-blue': '#00ffff',
                            'nexus-purple': '#ff00ff',
                        },
                        animation: {
                            'pulse-slow': 'pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite',
                            'border-flash': 'border-flash 1.5s infinite',
                            'text-glow': 'text-glow 2s infinite alternate',
                        },
                        keyframes: {
                            'border-flash': {
                                '0%, 100%': { 'border-color': 'rgba(255, 153, 0, 0.5)' },
                                '50%': { 'border-color': 'rgba(0, 255, 255, 1.0)' },
                            },
                            'text-glow': {
                                '0%, 100%': { 'text-shadow': '0 0 5px #ff9900, 0 0 10px #ff00ff' },
                                '50%': { 'text-shadow': '0 0 10px #00ffff, 0 0 20px #ff9900' },
                            },
                        }
                    },
                }
            }
        </script>

        <style>
            /* Global Styles for Futuristic Look */
            body {
                font-family: 'Inter', sans-serif;
                margin: 0;
                overflow: hidden; /* Prevent scrollbar due to 3D background */
                background-color: #0d0d1a;
            }

            /* Canvas for Three.js Background */
            #nexus-canvas {
                position: fixed;
                top: 0;
                left: 0;
                width: 100vw;
                height: 100vh;
                z-index: -1;
                filter: brightness(1.2) contrast(1.1); /* Enhance vibrancy */
            }

            /* Main Content Container Overlay */
            #main-content {
                position: relative;
                z-index: 10;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 1rem;
            }

            /* Custom scrollbar for aesthetic */
            ::-webkit-scrollbar {
                width: 8px;
            }
            ::-webkit-scrollbar-track {
                background: #1a1a33;
            }
            ::-webkit-scrollbar-thumb {
                background: #ff9900;
                border-radius: 4px;
            }
            ::-webkit-scrollbar-thumb:hover {
                background: #00ffff;
            }
            
            /* Class to apply the glowing text effect */
            .glow-text {
                animation: text-glow 2s infinite alternate;
            }
        </style>
    </head>
    <body>

        <!-- Three.js Canvas Container -->
        <div id="nexus-canvas"></div>

        <!-- Main Content Overlay -->
        <div id="main-content">
            <div class="w-full max-w-4xl p-8 space-y-8 bg-black bg-opacity-80 backdrop-blur-md rounded-xl 
                        shadow-2xl border-4 border-nexus-purple animate-border-flash overflow-y-auto max-h-[90vh]">
                
                <!-- Title Header -->
                <header class="text-center pb-4 border-b border-nexus-blue/50">
                    <h1 class="text-5xl font-extrabold tracking-tight text-nexus-blue sm:text-6xl glow-text">
                        The 360 Protocol Nexus
                    </h1>
                    <p class="mt-2 text-xl font-medium text-bitcoin-gold animate-pulse-slow">
                        High-Level Briefing on Bitcoin's Trajectory
                    </p>
                </header>

                <!-- 1. Key Briefing Summary -->
                <section class="p-6 bg-black/50 rounded-lg border border-nexus-purple/50">
                    <h2 class="text-3xl font-bold text-nexus-blue mb-4 glow-text">
                        Hyper-Dimensional Synthesis: The Core Mandate
                    </h2>
                    <p class="text-lg leading-relaxed text-gray-200">
                        {{ content.briefing | safe }}
                    </p>
                </section>

                <!-- 2. Intelligent Phrases Grid -->
                <section>
                    <h2 class="text-3xl font-bold text-nexus-blue mb-4 glow-text">
                        Core Protocol Truths
                    </h2>
                    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                        {% for phrase in content.phrases %}
                        <div class="p-4 bg-bitcoin-gold/10 border-l-4 border-bitcoin-gold rounded-r-lg shadow-md hover:bg-bitcoin-gold/20 transition duration-300">
                            <p class="text-lg font-semibold text-gray-100">
                                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 inline mr-2 text-bitcoin-gold" viewBox="0 0 20 20" fill="currentColor">
                                    <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd" />
                                </svg>
                                {{ phrase }}
                            </p>
                        </div>
                        {% endfor %}
                    </div>
                </section>
                
            </div>
        </div>

        <script>
            // --- Three.js Dynamic Background Logic for "360 Rotating Coloring Changing" Effect ---
            
            let scene, camera, renderer, icosahedron, light, ambientLight;

            function initThreeJS() {
                const container = document.getElementById('nexus-canvas');
                
                // 1. Scene Setup
                scene = new THREE.Scene();
                scene.fog = new THREE.FogExp2(0x0d0d1a, 0.005);

                // 2. Camera Setup
                camera = new THREE.PerspectiveCamera(75, container.clientWidth / container.clientHeight, 0.1, 1000);
                camera.position.z = 5;

                // 3. Renderer Setup
                renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
                renderer.setSize(container.clientWidth, container.clientHeight);
                container.appendChild(renderer.domElement);
                
                // 4. Geometry (The core "Shape Shifting" object)
                const geometry = new THREE.IcosahedronGeometry(2, 1);
                const material = new THREE.MeshPhongMaterial({
                    color: 0xff9900,
                    specular: 0x00ffff,
                    shininess: 150,
                    flatShading: true,
                    wireframe: true,
                    opacity: 0.8,
                    transparent: true
                });
                icosahedron = new THREE.Mesh(geometry, material);
                scene.add(icosahedron);
                
                // 5. Lighting (For "Color Changing" and vibrancy)
                ambientLight = new THREE.AmbientLight(0x404040, 5); // soft white light
                scene.add(ambientLight);

                light = new THREE.PointLight(0xff00ff, 1, 100);
                light.position.set(10, 10, 10);
                scene.add(light);

                const pointLight2 = new THREE.PointLight(0x00ffff, 1, 100);
                pointLight2.position.set(-10, -10, -10);
                scene.add(pointLight2);
                
                // Event Listeners for responsiveness
                window.addEventListener('resize', onWindowResize, false);
            }

            function onWindowResize() {
                const container = document.getElementById('nexus-canvas');
                camera.aspect = container.clientWidth / container.clientHeight;
                camera.updateProjectionMatrix();
                renderer.setSize(container.clientWidth, container.clientHeight);
            }

            let colorChangeTime = 0;
            const orbitRadius = 10;
            const orbitSpeed = 0.005;

            function animate() {
                requestAnimationFrame(animate);

                // 1. Rotation (Rotational Background)
                icosahedron.rotation.x += 0.0015;
                icosahedron.rotation.y += 0.0025;
                icosahedron.rotation.z += 0.001;

                // 2. Orbiting/Circling Effect (Camera moves slightly)
                const time = Date.now() * 0.0001;
                camera.position.x = Math.sin(time * 0.5) * orbitRadius * 0.5;
                camera.position.y = Math.cos(time * 0.5) * orbitRadius * 0.5;
                camera.lookAt(scene.position);


                // 3. Color Changing / Flashing Vibrant Schemes
                colorChangeTime += 0.01;
                
                // Fluctuating object color between gold and cyan/purple
                const r1 = Math.sin(colorChangeTime * 0.5) * 0.5 + 0.5;
                const g1 = Math.cos(colorChangeTime * 0.8) * 0.5 + 0.5;
                const b1 = Math.sin(colorChangeTime * 0.3) * 0.5 + 0.5;
                icosahedron.material.color.setRGB(r1, g1, b1);
                icosahedron.material.specular.setRGB(1-r1, 1-g1, 1-b1);
                
                // Fluctuating light intensity (Flashing)
                light.intensity = Math.sin(colorChangeTime * 5) * 0.5 + 1.5;
                
                renderer.render(scene, camera);
            }
            
            window.onload = function() {
                initThreeJS();
                animate();
            };

        </script>
    </body>
    </html>
    """
    return render_template_string(html_template, content=content)

# This standard block is needed for running Flask locally.
if __name__ == '__main__':
    # When deployed to canvas, the entry point will be the index function.
    # For local testing, uncomment the line below:
    app.run(debug=True, port=4201)
    print("Flask App is defined. To run, use 'flask run' or an equivalent command.")