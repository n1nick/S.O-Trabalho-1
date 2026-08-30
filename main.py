import os
import time
import random
import sys


def experimento_fork(num_filhos=5):
    print(f"Processo PAI (PID: {os.getpid()}) iniciando o experimento...\n")
    filhos_criados = []
    for i in range(num_filhos):
        pid = os.fork()
        if pid == 0:
            meu_pid = os.getpid()
            tempo_cpu = random.uniform(0.1, 1.5)
            print(
                f"[CRIADO] Filho {i + 1} (PID: {meu_pid}) criado. Tempo de execução simulado: {tempo_cpu:.2f}s"
            )
            time.sleep(tempo_cpu)
            print(f"[FIM] Filho {i + 1} (PID: {meu_pid}) terminou o trabalho.")
            os._exit(i + 1)
        else:
            filhos_criados.append(pid)
    print(
        f"\n[PAI] Todos os filhos foram criados na ordem dos PIDs: {filhos_criados}\n"
    )
    filhos_finalizados = []
    for _ in range(num_filhos):
        pid_finalizado, status = os.wait()
        codigo_retorno = status >> 8
        filhos_finalizados.append(pid_finalizado)
        print(
            f"[PAI] Recolheu via wait() o filho com PID: {pid_finalizado} | Código de Retorno: {codigo_retorno}"
        )
    print("\n" + "=" * 40)
    print("RESULTADO DO EXPERIMENTO")
    print("=" * 40)
    print(f"Ordem de CRIAÇÃO (PIDs): {filhos_criados}")
    print(f"Ordem de TÉRMINO (PIDs): {filhos_finalizados}")


if __name__ == "__main__":
    experimento_fork(5)
