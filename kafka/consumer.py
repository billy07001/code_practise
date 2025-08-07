from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'my-topic',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='my-group'
)

print('[Consumer] 等待接收訊息...')
for msg in consumer:
    print(f'[Consumer] 收到: {msg.value.decode()}')
