import pika
import sys
# 1. Estabelece conexão com o Broker local
conexao = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
canal = conexao.channel()

canal.queue_declare(queue='fila_comprovantes', durable=True)
# 3. Pega o argumento do terminal ou usa um texto padrão
mensagem = " ".join(sys.argv[1:]) or "Gerar comprovante padrao"
# 4. Publica a mensagem na fila
canal.basic_publish(
exchange='',
routing_key='fila_comprovantes',
body=mensagem,
properties=pika.BasicProperties(
delivery_mode=pika.DeliveryMode.Persistent # A mensagem é salva em disco
))
print(f" [x] Requisição Web recebida. Pedido enviado para a fila: '{mensagem}'")
conexao.close()