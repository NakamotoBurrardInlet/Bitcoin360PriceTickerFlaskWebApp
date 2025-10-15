import json
from flask import Flask, render_template_string

app = Flask(__name__)

# --- Content Briefing Generated Using Specified Keywords (RETAINED) ---
# This briefing integrates the requested terms: HISTORY, NAVIGATION, PREDICTION, 37TRILLION, 1MILLION-7HUNDREDTHOUSAND.
BITCOIN_BRIEFING = """
Bitcoin, as the foundational layer of digital finance, embodies a profound technological leap. Its immutable ledger provides a perfect **HISTORY** of value transfer, allowing us to **NAVIGATION** the complex landscape of future monetary systems. The protocol’s fixed scarcity and predictable issuance schedule offer a mechanism for accurate global economic **PREDICTION**. We stand at the precipice of recognizing its total market impact, which is projected to intersect with global liquidity reserves, potentially reaching a valuation epoch exceeding **37TRILLION**. The journey of this asset—from its humble genesis to milestones like the $\$**1MILLION-7HUNDREDTHOUSAND** price target—is not merely financial speculation, but a cryptographic blueprint for decentralized governance and ultimate financial sovereignty.
"""

# --- Intelligent Bitcoin Phrases and Summaries (RETAINED) ---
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
    Renders the single-page Bitcoin web application with the new Decentralized Ledger Grid concept.
    The HTML includes Three.js for the dynamic particle field background.
    """
    
    # Passing the content to the template
    content = {
        'briefing': BITCOIN_BRIEFING,
        'phrases': BITCOIN_PHRASES,
    }

    # New conceptual design: Decentralized Ledger Grid
    html_template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Decentralized Ledger Grid | Protocol 01</title>
        <!-- Load Tailwind CSS -->
        <script src="https://cdn.tailwindcss.com"></script>
        <!-- Load Three.js -->
        <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
        
        <script>
            // Set Tailwind Configuration for the new color scheme
            tailwind.config = {
                theme: {
                    extend: {
                        colors: {
                            'ledger-cyan': '#00ffff',
                            'ledger-green': '#00ff00',
                            'dark-bg': '#000814',
                        },
                        animation: {
                            'scan-line': 'scan 2s infinite linear',
                            'pulse-slow': 'pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite',
                        },
                        keyframes: {
                            'scan': {
                                '0%': { 'opacity': '0.1', 'transform': 'translateY(0%)' },
                                '50%': { 'opacity': '0.6', 'transform': 'translateY(100vh)' },
                                '100%': { 'opacity': '0.1', 'transform': 'translateY(0%)' },
                            },
                        }
                    },
                }
            }
        </script>

        <style>
            /* Global Styles for Data Grid Look */
            body {
                font-family: 'Inter', sans-serif;
                margin: 0;
                overflow: hidden;
                background-color: #000814;
            }

            /* Canvas for Three.js Particle Field Background */
            #ledger-canvas {
                position: fixed;
                top: 0;
                left: 0;
                width: 100vw;
                height: 100vh;
                z-index: -1;
            }

            /* Main Content Container Overlay */
            #main-content {
                position: relative;
                z-index: 10;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 2rem 1rem;
                overflow-y: auto; /* Allow content scrolling */
            }
            
            /* Visual Grid Overlay (Subtle effect) */
            .grid-overlay {
                background-image: linear-gradient(to right, rgba(0, 255, 255, 0.1) 1px, transparent 1px),
                                  linear-gradient(to bottom, rgba(0, 255, 255, 0.1) 1px, transparent 1px);
                background-size: 25px 25px;
            }

            /* Flashing Scanline Effect */
            .scanline {
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 2px;
                background: linear-gradient(to right, transparent, #00ffff, transparent);
                animation: scan 10s infinite linear;
                z-index: 50;
            }

            /* Custom scrollbar for aesthetic */
            ::-webkit-scrollbar {
                width: 8px;
            }
            ::-webkit-scrollbar-track {
                background: #000814;
            }
            ::-webkit-scrollbar-thumb {
                background: #00ffff;
                border-radius: 4px;
            }
            ::-webkit-scrollbar-thumb:hover {
                background: #00ff00;
            }

        </style>
    </head>
    <body>

        <!-- Three.js Canvas Container -->
        <div id="ledger-canvas"></div>
        <div class="scanline"></div>

        <!-- Main Content Overlay -->
        <div id="main-content" class="grid-overlay">
            <div class="w-full max-w-5xl p-6 md:p-10 space-y-12 bg-dark-bg/80 backdrop-blur-sm rounded-lg border-2 border-ledger-cyan/50 shadow-[0_0_20px_rgba(0,255,255,0.4)]">
                
                <!-- Title Header (Conceptual: Data Stream Title) -->
                <header class="text-center pb-6 border-b border-ledger-cyan/50">
                    <h1 class="text-4xl md:text-5xl font-mono font-bold tracking-widest text-ledger-cyan shadow-[0_0_10px_#00ffff]">
                        DECENTRALIZED LEDGER GRID
                    </h1>
                    <p class="mt-2 text-lg font-light text-ledger-green animate-pulse-slow">
                        Protocol 01: Global Financial State Machine
                    </p>
                </header>

                <!-- 1. Genesis Block (Key Briefing Summary) -->
                <section class="p-6 bg-dark-bg/90 rounded-md border border-ledger-green/50 shadow-inner shadow-ledger-green/20">
                    <h2 class="flex items-center text-2xl font-bold text-ledger-green mb-4">
                        <span class="text-3xl mr-3 font-mono">>>></span> GENESIS BLOCK: Hyper-Dimensional Synthesis
                    </h2>
                    <p class="text-base leading-relaxed text-gray-300 font-mono border-l-4 border-ledger-green pl-4">
                        {{ content.briefing | safe }}
                    </p>
                </section>

                <!-- 2. Protocol Manifests (Intelligent Phrases Grid) -->
                <section>
                    <h2 class="flex items-center text-2xl font-bold text-ledger-cyan mb-6">
                        <span class="text-3xl mr-3 font-mono">///</span> PROTOCOL MANIFESTS: Core Truths
                    </h2>
                    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                        {% for phrase in content.phrases %}
                        <div class="p-4 bg-dark-bg border border-ledger-cyan/20 rounded-sm shadow-md hover:border-ledger-cyan transition duration-200">
                            <p class="text-sm font-mono text-gray-200">
                                <span class="text-ledger-green font-bold mr-2">></span> {{ phrase }}
                            </p>
                        </div>
                        {% endfor %}
                    </div>
                </section>
                
            </div>
        </div>

        <script>
            // --- Three.js Dynamic Background Logic: Particle Field Data Stream ---
            
            let scene, camera, renderer, particles, particleCount = 1000;
            let clock = new THREE.Clock();

            function initThreeJS() {
                const container = document.getElementById('ledger-canvas');
                
                // 1. Scene Setup
                scene = new THREE.Scene();
                scene.fog = new THREE.FogExp2(0x000814, 0.05);

                // 2. Camera Setup
                camera = new THREE.PerspectiveCamera(60, container.clientWidth / container.clientHeight, 1, 1000);
                camera.position.z = 200;

                // 3. Renderer Setup
                renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
                renderer.setSize(container.clientWidth, container.clientHeight);
                renderer.setClearColor(0x000814, 1);
                container.appendChild(renderer.domElement);
                
                // 4. Particle System (The new 360 degree effect)
                const geometry = new THREE.BufferGeometry();
                const positions = new Float32Array(particleCount * 3);
                const colors = new Float32Array(particleCount * 3);
                const sizes = new Float32Array(particleCount);
                
                const color = new THREE.Color();
                
                for (let i = 0; i < particleCount; i++) {
                    // Random positions in a large cube
                    positions[i * 3 + 0] = (Math.random() * 400 - 200); 
                    positions[i * 3 + 1] = (Math.random() * 400 - 200);
                    positions[i * 3 + 2] = (Math.random() * 400 - 200);

                    // Color variation (cyan/green/white)
                    color.setHex( Math.random() > 0.5 ? 0x00ffff : 0x00ff00 );
                    colors[i * 3 + 0] = color.r;
                    colors[i * 3 + 1] = color.g;
                    colors[i * 3 + 2] = color.b;

                    // Size variation
                    sizes[i] = Math.random() * 3 + 1;
                }
                
                geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
                geometry.setAttribute('color', new THREE.BufferAttribute(colors, 3));
                geometry.setAttribute('size', new THREE.BufferAttribute(sizes, 1));

                const material = new THREE.PointsMaterial({
                    size: 5,
                    vertexColors: true,
                    blending: THREE.AdditiveBlending,
                    transparent: true,
                    sizeAttenuation: true
                });

                particles = new THREE.Points(geometry, material);
                scene.add(particles);

                // Event Listeners for responsiveness
                window.addEventListener('resize', onWindowResize, false);
            }

            function onWindowResize() {
                const container = document.getElementById('ledger-canvas');
                camera.aspect = container.clientWidth / container.clientHeight;
                camera.updateProjectionMatrix();
                renderer.setSize(container.clientWidth, container.clientHeight);
            }

            function animate() {
                requestAnimationFrame(animate);

                const delta = clock.getDelta();
                const positions = particles.geometry.attributes.position.array;
                
                // 1. Rotation/Movement (360 degree rotational effect)
                particles.rotation.y += 0.0005; // Slow rotation of the entire field
                particles.rotation.x += 0.0002;

                // 2. Data Stream Effect (Particles move towards the camera, then reset)
                for (let i = 0; i < particleCount; i++) {
                    positions[i * 3 + 2] += 2; // Move particles forward (Z-axis)

                    // If particle moves past the camera, reset it to the back
                    if (positions[i * 3 + 2] > 200) {
                        positions[i * 3 + 2] = -200;
                    }
                }
                particles.geometry.attributes.position.needsUpdate = true;
                
                // 3. Flashing/Color Shifting (Subtle color shift on the particles themselves)
                const time = Date.now() * 0.0005;
                particles.material.color.setHSL( Math.abs(Math.sin(time * 0.05)) * 0.1 + 0.55, 1.0, 0.5); // Subtle hue shift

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
    # app.run(debug=True)
    print("Flask App is defined. To run, use 'flask run' or an equivalent command.")
