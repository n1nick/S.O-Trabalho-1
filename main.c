#include <stdio.h>
// #include <sys/types.h>
#include <unistd.h>
int main(){
  unsigned int x = 10;
  printf("Antes do fork(), Meu PID (PAI): [%d]\n",getpid());
  fork();
  //A partir desse ponto - executado tanto pelo pai quanto pelo filho.
  printf("Depois do fork(), Meu PID: [%d]\n",getpid());
  printf("valor: x: %d\n",x);
  sleep(30);
  return 0;
}
