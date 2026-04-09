from flask import Flask, jsonify

app = Flask(__name__)

def check_if_prime(n):
    """Returns True if n is prime, False otherwise."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

@app.route('/prime_number/<int:number>', methods=['GET'])
def is_prime_endpoint(number):
    result = check_if_prime(number)
    
    response_data = {
        "Number": number,
        "isPrime": result
    }
    
    return jsonify(response_data)

if __name__ == '__main__':
    app.run(port=5000)