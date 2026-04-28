// Función para calcular ácido libre (HA) y ácido disociado (A⁻)
// Basado en la ecuación de Henderson-Hasselbalch
function calculateAcidDissociation(pka, totalConcentration, ph) {
    if (totalConcentration <= 0) {
        throw new Error("La concentración total debe ser mayor que cero");
    }
    
    if (ph < 0 || ph > 14) {
        throw new Error("El pH debe estar entre 0 y 14");
    }
    
    // ratio = [A⁻]/[HA] = 10^(pH - pKa)
    const ratio = Math.pow(10, ph - pka);
    
    // [HA] = Ct / (1 + ratio)
    const ha = totalConcentration / (1 + ratio);
    
    // [A⁻] = Ct - [HA]
    const aMinus = totalConcentration - ha;
    
    // Porcentajes
    const percentDissociated = (aMinus / totalConcentration) * 100;
    const percentFree = (ha / totalConcentration) * 100;
    
    return {
        pka: pka,
        totalConcentration: totalConcentration,
        ph: ph,
        ratio: ratio,
        ha: ha,           // Ácido libre (no disociado)
        aMinus: aMinus,  // Ácido disociado (forma conjugada)
        percentDissociated: percentDissociated,
        percentFree: percentFree
    };
}

// Manejo del formulario de cálculo de ácido
document.getElementById('acidCalculator').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const acidType = document.getElementById('acidType').value;
    const totalConcentration = parseFloat(document.getElementById('totalConcentration').value);
    const phValue = parseFloat(document.getElementById('phValue').value);
    const resultDiv = document.getElementById('acidResult');
    
    // Validar que se haya seleccionado un ácido
    if (acidType === '') {
        resultDiv.innerHTML = '<p><strong>Error:</strong> Por favor, seleccione un ácido de la lista</p>';
        resultDiv.className = 'result error show';
        return;
    }
    
    const pka = parseFloat(acidType);
    
    // Validar los valores ingresados
    if (isNaN(pka) || isNaN(totalConcentration) || isNaN(phValue)) {
        resultDiv.innerHTML = '<p><strong>Error:</strong> Por favor, ingrese todos los valores numéricos</p>';
        resultDiv.className = 'result error show';
        return;
    }
    
    if (totalConcentration <= 0) {
        resultDiv.innerHTML = '<p><strong>Error:</strong> La concentración debe ser mayor que cero</p>';
        resultDiv.className = 'result error show';
        return;
    }
    
    if (phValue < 0 || phValue > 14) {
        resultDiv.innerHTML = '<p><strong>Error:</strong> El pH debe estar entre 0 y 14</p>';
        resultDiv.className = 'result error show';
        return;
    }
    
    try {
        const result = calculateAcidDissociation(pka, totalConcentration, phValue);
        
        resultDiv.innerHTML = `
            <div class="result-summary">
                <p><strong>Ácido:</strong> ${getAcidName(pka)} | <strong>pKa:</strong> ${result.pka} | <strong>pH:</strong> ${result.ph.toFixed(2)}</p>
                <p><strong>Concentración total:</strong> ${result.totalConcentration.toFixed(4)} M</p>
            </div>
            <hr>
            <div class="result-values">
                <p class="result-highlight dissociated">
                    <strong>✓ ÁCIDO DISOCIADO [A⁻]:</strong><br>
                    ${result.aMinus.toFixed(4)} M<br>
                    <small>(${result.percentDissociated.toFixed(2)}%)</small>
                </p>
                <p class="result-highlight">
                    <strong>Ácido libre [HA]:</strong><br>
                    ${result.ha.toFixed(4)} M<br>
                    <small>(${result.percentFree.toFixed(2)}%)</small>
                </p>
            </div>
            <hr>
            <div class="formula-box">
                <p class="formula"><strong>Cálculo:</strong></p>
                <p class="formula">Proporción = 10^(${result.ph.toFixed(2)} - ${result.pka}) = ${result.ratio.toFixed(4)}</p>
                <p class="formula"><strong>[A⁻] =</strong> ${result.totalConcentration.toFixed(4)} × ${result.ratio.toFixed(4)}/(1+${result.ratio.toFixed(4)}) = <strong>${result.aMinus.toFixed(4)} M</strong></p>
                <p class="formula"><strong>[HA] =</strong> ${result.totalConcentration.toFixed(4)} × 1/(1+${result.ratio.toFixed(4)}) = ${result.ha.toFixed(4)} M</p>
            </div>
        `;
        resultDiv.className = 'result success show';
    } catch (error) {
        resultDiv.innerHTML = `<p><strong>Error:</strong> ${error.message}</p>`;
        resultDiv.className = 'result error show';
    }
});

// Función auxiliar para obtener el nombre del ácido
function getAcidName(pka) {
    const acids = {
        '2.97': 'Salicílico',
        '3.13': 'Cítrico',
        '3.15': 'Retinoico',
        '3.40': 'Málico',
        '3.41': 'Mandélico',
        '3.83': 'Glicólico',
        '3.86': 'Láctico',
        '4.55': 'Azelaico',
        '4.7': 'Acido Ascorbico'
    };
    return acids[pka.toString()] || 'Desconocido';
}

// Inicializar la página
document.addEventListener('DOMContentLoaded', function() {
    console.log('Calculadora de ácidos cargada');
});