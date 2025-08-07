from kafka import KafkaProducer

producer = KafkaProducer(bootstrap_servers='localhost:9092')

for i in range(5):
    msg = f'第 {i+1} 個訊息 from Python'.encode('utf-8')
    print(f'[Producer] 發送: {msg.decode()}')
    producer.send('my-topic', msg)

producer.flush()
