## Desplegar en Kubernetes

Desde la carpeta `log-output`, con el clúster k3d `k3s-default` en marcha,
prepara la imagen si es la primera vez que despliegas en ese clúster:

```bash
docker build -t log-output:1.1 .
k3d image import log-output:1.1 -c k3s-default
```

Aplica el manifiesto y espera a que el despliegue esté listo:

```bash
kubectl apply -f manifests/deployment.yaml
kubectl rollout status deployment/log-output
```

## Reiniciar y comprobar los logs

```bash
kubectl rollout restart deployment/log-output
kubectl rollout status deployment/log-output
kubectl logs -f deployment/log-output
```

La aplicación genera una cadena al arrancar. Cada cinco segundos muestra
esa misma cadena con una marca de tiempo nueva. Pulsa Ctrl+C para salir de los logs.