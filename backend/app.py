from flask import Flask,request, jsonify 
# Flask- API olusturmak icin kualnilir yanini server acar
# request-kulanicin gönderdiyi isteyi okumak icin kulanilir
# jsonify-python yazdigi veriyi, JSON res.. olarak cevirip kulaniciya döndürmek icin kulanilir
from flask_cors import CORS #frontendle backendi birbirne baglmak icin kulanilir
#CORS = Cross-Orign-Resource-Sharing
import socket#bigisayarlar arsinda baglanti kurmak icin kulanilir
app = Flask(__name__)# flask uygulamsin baslatiyoruz
CORS(app)# CORS'u akiv adiyoruz

def scan_port(target_ip,port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        result = sock.connect_ex((target_ip,port))
        sock.close()
        return result == 0
    except:
        return False
    

#post- amac sunucuya veri gondermeke ve ya bir sey  olusturmak
@app.get('/scan') #get - amac sunucudan veri almak, URL uzerinden gönderilir
def scan():
    target_ip = request.args.get('target_ip','127.0.0.1')
    print("Scanning target:", target_ip)

    ports =[21,22,23,80,443,3306,8080]
    results = []
    
    for port in ports:
      
        results.append({
            "port":port,
            'target_ip':target_ip #"status": "open" if scan_port(target_ip,port)  else "close"
        })
        print(port,target_ip )
        
    return jsonify({
#Bu kısım backend’in React’e (*tarayıcıya) cevap olarak veri göndermesi demek.
#Python’daki dict / list gibi verileri alıp JSON formatına çevirir ve HTTP response olarak geri gönderir.   
        "target_ip":target_ip,
        'results':results
    })   
   
if __name__ == '__main__':
    app.run(host = '0.0.0.0' , port = 5000, debug=True)

# if __name__ == '__main__':
#     app.run(debug=True)
# Bu satır aslında diyor ki:

# “Eğer bu dosya direkt çalıştırılıyorsa, yani ana program bu dosya ise → server’ı aç.” ✅

# Ama eğer bu dosya başka bir dosyadan import ediliyorsa,

# “server açılmasın, sadece kodları kullan” ❌