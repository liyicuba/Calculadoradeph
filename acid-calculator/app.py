from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import math
import os

app = Flask(__name__, static_folder='.')
CORS(app)

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('.', filename)

# Helper function to calculate pH
def calculate_ph(concentration, ka):
    """
    Calculate pH of a weak acid solution
    """
    # For a weak acid: HA ⇌ H+ + A-
    # Ka = [H+][A-]/[HA]
    # Assuming [H+] = [A-] and [HA] ≈ initial_concentration - [H+]
    # Ka = [H+]^2 / (initial_concentration - [H+])
    # [H+]^2 + Ka*[H+] - Ka*initial_concentration = 0
    # Using quadratic formula: [H+] = (-b + sqrt(b^2 - 4ac)) / 2a
    a = 1
    b = ka
    c = -ka * concentration
    
    discriminant = b**2 - 4*a*c
    if discriminant < 0:
        return None
    
    h_plus = (-b + math.sqrt(discriminant)) / (2*a)
    ph = -math.log10(h_plus)
    
    return ph

# Helper function to calculate acid proportions
def calculate_proportions(concentration, ka, ph):
    """
    Calculate the proportions of acid and conjugate base
    """
    # Using the Henderson-Hasselbalch equation: pH = pKa + log([A-]/[HA])
    pka = -math.log10(ka)
    ratio = 10**(ph - pka)
    
    # Calculate concentrations
    total_concentration = concentration
    acid_concentration = total_concentration / (1 + ratio)
    base_concentration = total_concentration - acid_concentration
    
    return {
        'acid': acid_concentration,
        'base': base_concentration,
        'ratio': ratio
    }

@app.route('/api')
def api_info():
    return jsonify({
        'message': 'Acid Calculator Backend API',
        'endpoints': {
            'POST /calculate-ph': 'Calculate pH of acid solution',
            'POST /calculate-proportions': 'Calculate acid/base proportions'
        }
    })

@app.route('/calculate-ph', methods=['POST'])
def calculate_ph_endpoint():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
            
        concentration = data.get('concentration')
        ka = data.get('ka')
        
        if concentration is None or ka is None:
            return jsonify({'error': 'Concentration and Ka values are required'}), 400
            
        concentration = float(concentration)
        ka = float(ka)
        
        if concentration <= 0 or ka <= 0:
            return jsonify({'error': 'Concentration and Ka must be positive values'}), 400
            
        ph = calculate_ph(concentration, ka)
        
        if ph is None:
            return jsonify({'error': 'Unable to calculate pH with given parameters'}), 400
            
        return jsonify({
            'ph': round(ph, 2),
            'concentration': concentration,
            'ka': ka
        })
        
    except ValueError:
        return jsonify({'error': 'Invalid data format. Please provide numeric values.'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/calculate-proportions', methods=['POST'])
def calculate_proportions_endpoint():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
            
        concentration = data.get('concentration')
        ka = data.get('ka')
        ph = data.get('ph')
        
        if concentration is None or ka is None or ph is None:
            return jsonify({'error': 'Concentration, Ka, and pH values are required'}), 400
            
        concentration = float(concentration)
        ka = float(ka)
        ph = float(ph)
        
        if concentration <= 0 or ka <= 0 or ph < 0 or ph > 14:
            return jsonify({'error': 'Concentration and Ka must be positive, pH must be between 0 and 14'}), 400
            
        proportions = calculate_proportions(concentration, ka, ph)
        
        return jsonify({
            'acid_concentration': round(proportions['acid'], 4),
            'base_concentration': round(proportions['base'], 4),
            'ratio': round(proportions['ratio'], 4),
            'concentration': concentration,
            'ka': ka,
            'ph': ph
        })
        
    except ValueError:
        return jsonify({'error': 'Invalid data format. Please provide numeric values.'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)