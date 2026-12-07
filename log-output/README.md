# Log output

Al arrancar, la aplicación genera un UUID y lo guarda en memoria. Cada
cinco segundos escribe en los logs la hora UTC y ese UUID. `GET /status`
devuelve la hora UTC actual y el mismo UUID en texto plano.

## Desplegar en Kubernetes

Desde la carpeta `log-output` en Ubuntu, con el contexto `k3d-k3s-default`
y la clase Ingress `traefik` disponible:

```bash
docker build -t log-output:1.7 .
k3d image import log-output:1.7 -c k3s-default
kubectl apply -f manifests/deployment.yaml
kubectl rollout status deployment/log-output
kubectl apply -f manifests/service.yaml -f manifests/ingress.yaml
kubectl get service/log-output-svc ingress/log-output-ingress
kubectl logs deployment/log-output --tail=5
```

## Comprobar el Ingress

Si k3d publica el puerto HTTP del balanceador en `8081` de Ubuntu, prueba
`http://127.0.0.1:8081/status`. Si no hay un puerto publicado, deja abierto
este comando en Ubuntu para acceder al controlador Traefik:

```bash
kubectl -n kube-system port-forward service/traefik 17017:80
```

En otra terminal de Ubuntu, ejecuta `curl -i http://127.0.0.1:17017/status`.
Para comprobarlo desde Windows, reenvía el puerto remoto `17017` en la
pestaña **Puertos** de VS Code Remote SSH y abre la dirección reenviada
añadiendo `/status`. Si usas el puerto publicado por k3d, reenvía `8081`.

El endpoint debe responder con HTTP 200, una hora UTC y un UUID. Al
recargar, cambia la hora y se mantiene el UUID, que coincide con los logs
del pod.

El Ingress también define `/pingpong`. Para comprobar esa ruta en la
misma dirección que `/status`, despliega [Ping-pong](../ping-pong/README.md).