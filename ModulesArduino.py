from pyfirmata import Arduino, util
import time

class ModulesArduino:
    def __init__(self, port='COM3'):
        try:
            self.board = Arduino(port)
            self.it = util.Iterator(self.board)
            self.it.start()
            print("Arduino conectado com sucesso.")
        except Exception as erro:
            print("Erro ao inicializar o módulo Arduino: ", erro)

    def communication_arduino_gate(self, pin: int, action: str):
        """
        Envia comando para o Arduino abrir ou fechar o "portão" (um LED ou relé no pino especificado).
        """
        try:
            self.board.digital[pin].mode = 1 
            if action == 'open':
                self.board.digital[pin].write(1)
                print(f"Gate (pino {pin}) aberto.")
            elif action == 'close':
                self.board.digital[pin].write(0)
                print(f"Gate (pino {pin}) fechado.")
            else:
                print("Ação inválida. Use 'open' ou 'close'.")
        except Exception as erro:
            print("Erro ao comunicar com o Arduino: ", erro)

    def read_analog_input(self, pin=0):
        """
        Lê e retorna o valor de um pino analógico (A0 a A5).
        """
        try:
            analog_input = self.board.analog[pin]
            analog_input.enable_reporting()
            time.sleep(0.1)
            value = analog_input.read()
            print(f"Valor lido no analógico A{pin}: {value}")
            return value
        except Exception as erro:
            print("Erro ao ler pino analógico: ", erro)
            return None

    def close(self):
        """
        Fecha a comunicação com o Arduino.
        """
        try:
            self.board.exit()
            print("Conexão com o Arduino encerrada.")
        except Exception as erro:
            print("Erro ao encerrar conexão com o Arduino: ", erro)
