# Ping-pong

`GET /pingpong` devuelve `pong 0` en la primera petición y aumenta el
contador en cada petición posterior. El contador se guarda en memoria
y vuelve a cero al reiniciarse el proceso.

## Desplegar en Kubernetes

Desde la carpeta `ping-pong` en Ubuntu, selecciona el contexto
`k3d-k3s-default`. Para probar ambas rutas, despliega también `log-output`.

```bash
docker build -t ping-pong:1.9 .
k3d image import ping-pong:1.9 -c k3s-default
kubectl apply -f manifests/deployment.yaml
kubectl rollout status deployment/ping-pong
kubectl apply -f manifests/service.yaml
kubectl apply -f ../log-output/manifests/ingress.yaml
```

El Ingress compartido dirige `/pingpong` a `ping-pong-svc` y `/status`
a `log-output-svc`.

## Comprobar el acceso

Si el puerto HTTP del clúster ya está publicado en Ubuntu, usa ese
puerto. Si no está publicado, reutiliza el reenvío a Traefik en `17017`
o inícialo con este comando en una terminal de Ubuntu:

```bash
kubectl -n kube-system port-forward service/traefik 17017:80
```

En otra terminal, ejecuta dos veces
`curl -fsS http://127.0.0.1:17017/pingpong`. Con un proceso recién iniciado
deben aparecer `pong 0` y `pong 1`. Comprueba también
`curl -fsS http://127.0.0.1:17017/status`, que devuelve la hora y el UUID
de Log output. Para probar en Windows, usa la dirección reenviada que
muestra VS Code Remote SSH y añade `/pingpong` o `/status`.