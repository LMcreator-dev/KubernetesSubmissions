# Log output — Ejercicio 1.1

Al arrancar, la aplicación genera una cadena aleatoria y la guarda en memoria.
Cada cinco segundos escribe en los logs la hora UTC y esa misma cadena.

## Arrancar en Kubernetes

Desde la carpeta `log-output`, construye la imagen Docker:

```bash
docker build -t log-output:1.1 .
```

Importa la imagen en el clúster k3d y crea el despliegue:

```bash
k3d image import log-output:1.1 -c k3s-default
kubectl create deployment log-output --image=log-output:1.1
kubectl rollout status deployment/log-output
```

## Consultar los logs

```bash
kubectl logs -f deployment/log-output
```

Comprueba que la hora cambia cada cinco segundos y que la cadena se mantiene.
Pulsa Ctrl+C para salir de la vista de logs. La aplicación seguirá ejecutándose.