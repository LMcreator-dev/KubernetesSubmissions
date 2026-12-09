# Ping-pong

`GET /pingpong` responde `pong 0` en la primera petición de un volumen
vacío. Guarda el total de peticiones en `/data/ping-count.txt`, en el
volumen persistente compartido con Log output.

## Desplegar en Kubernetes

Prepara el PV y el PVC siguiendo el [README de Log output](../log-output/README.md).
Desde la carpeta `ping-pong` en Ubuntu, con el contexto `k3d-k3s-default`:

```bash
docker build -t ping-pong:1.11 .
k3d image import ping-pong:1.11 -c k3s-default
kubectl -n default apply -f manifests/deployment.yaml
kubectl -n default rollout status deployment/ping-pong
kubectl -n default apply -f manifests/service.yaml
```

## Comprobar el contador

Con el Ingress compartido aplicado y Traefik accesible en `17017`, consulta
`http://127.0.0.1:17017/pingpong` y después `/status`. Si Ping-pong responde
`pong N`, Log output muestra `Ping / Pongs: N+1` mientras no llegue otra
petición a `/pingpong`.

Reinicia el Deployment con `kubectl -n default rollout restart deployment/ping-pong`
y espera con `kubectl -n default rollout status deployment/ping-pong`.
Consulta `/status` antes de enviar otra petición a `/pingpong`. El total
debe coincidir con el valor anterior al reinicio.