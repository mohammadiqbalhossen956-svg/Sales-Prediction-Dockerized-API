from flask import Flask, request, jsonify
import numpy as np

app = Flask(__name__)

# একটি ডামি প্রেডিকশন ফাংশন (যেহেতু আপনার পুরনো মডেলটি প্লেইন টেক্সট কোড ছিল)
def get_prediction(tv, radio, newspaper):
    # আপনার লিনিয়ার রিগ্রেশন ফর্মুলা: Sales = b0 + b1*TV + b2*Radio + b3*Newspaper
    # এখানে আমরা একটি সিম্পল ক্যালকুলেশন দেখাচ্ছি
    sales = (tv * 0.04) + (radio * 0.18) + (newspaper * 0.001) + 2.9
    return round(sales, 2)

@app.route('/')
def home():
    return "Sales Prediction API is Running!"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # ইউজার থেকে JSON ডেটা গ্রহণ
        data = request.get_json()
        tv = data['tv']
        radio = data['radio']
        newspaper = data['newspaper']
        
        # প্রেডিকশন করা
        result = get_prediction(tv, radio, newspaper)
        
        return jsonify({
            'status': 'success',
            'predicted_sales': result,
            'unit': 'Thousand Dollars'
        })
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    # Pydroid 3 তে লোকালহোস্টে চালানোর জন্য
    app.run(host='0.0.0.0', port=5000)
