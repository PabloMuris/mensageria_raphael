import pika
import time
# 1. Estabelece conexão com o Broker local
conexao = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
canal = conexao.channel()
canal.queue_declare(queue='fila_comprovantes', durable=True)
# 2. Define o que fazer quando uma mensagem chegar
def callback(ch, method, properties, body):
    print(f" [x] Processando: {body.decode()}")
    time.sleep(5) # Simula um trabalho pesado de 5 segundos (I/O)
    print(" [x] Comprovante gerado em PDF com sucesso!")
    # Confirma para o broker que a mensagem pode ser apagada da fila
    ch.basic_ack(delivery_tag=method.delivery_tag)
# 3. Configura o worker para pegar 1 mensagem por vez (Load Balancing)
canal.basic_qos(prefetch_count=1)
# 4. Inicia o consumo
canal.basic_consume(queue='fila_comprovantes', on_message_callback=callback)
print(' [*] Worker iniciado. Aguardando mensagens. CTRL+C para sair.')
canal.start_consuming()