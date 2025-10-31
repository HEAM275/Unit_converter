// static/js/script.js

// Mapeo de iconos por tipo
const ICONOS = {
    longitud: '📏',
    peso: '⚖️',
    temperatura: '🌡️'
};

// Variables globales
let tipoActivo = null;
const unidades = window.UNIDADES_DATA || {};

// Inicializar al cargar
document.addEventListener('DOMContentLoaded', () => {
    const navTabs = document.querySelectorAll('.nav-tab');
    const form = document.getElementById('conversionForm');

    navTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            // Activar tab
            navTabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');

            const tipo = tab.dataset.tipo;
            tipoActivo = tipo;

            // Limpiar y llenar selects
            const origen = document.getElementById('unidad_origen');
            const destino = document.getElementById('unidad_destino');
            origen.innerHTML = '';
            destino.innerHTML = '';

            const lista = unidades[tipo] || [];
            lista.forEach(u => {
                const opt = document.createElement('option');
                opt.value = u;
                opt.textContent = u.charAt(0).toUpperCase() + u.slice(1);
                origen.appendChild(opt.cloneNode(true));
                destino.appendChild(opt);
            });

            // Mostrar formulario con animación
            form.classList.add('visible');
        });
    });

    // Manejar envío del formulario
    const formElement = document.getElementById('conversionForm');
    if (formElement) {
        formElement.addEventListener('submit', async (e) => {
            e.preventDefault();

            const data = {
                valor: parseFloat(document.getElementById('valor').value),
                unidad_origen: document.getElementById('unidad_origen').value,
                unidad_destino: document.getElementById('unidad_destino').value,
                tipo: tipoActivo
            };

            try {
                const res = await fetch('/convertir', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(data)
                });

                const result = await res.json();

                const resultadoDiv = document.getElementById('resultado');
                if (res.ok) {
                    resultadoDiv.textContent = 
                        `${result.valor_original} ${result.unidad_origen} = ${result.resultado} ${result.unidad_destino}`;
                    resultadoDiv.classList.add('show');
                } else {
                    alert('Error: ' + (result.detail || 'Conversión fallida'));
                    resultadoDiv.classList.remove('show');
                }
            } catch (err) {
                alert('Error de red: ' + err.message);
                document.getElementById('resultado').classList.remove('show');
            }
        });
    }
});