# MiniWebApp - Servicios Telemáticos

Este repositorio contiene el trabajo final de MiniWebApp de Gestión de Usuarios que ha sido desplegada usando **Docker**, **AWS EC2**, y un monitoreo con **Prometheus** y **Grafana**

1. ¿Qué aprendió al integrar Docker, AWS y Prometheus?
Aprendí a desplegar aplicaciones completas utilizando contenedores con Docker, a levantar instancias en un servidor gracias a AWS, monitorear métricas de sistema y aplicación con Prometheus pudiendo comprender cómo es que estas herramientas permiten automatizar los despliegues, mantener la consistencia en los entornos y obtener información en tiempo real sobre el comportamiento de una aplicación.

2. ¿Qué fue lo más desafiante y cómo lo resolvería en un entorno real?
Lo más dificil fue configurar correctamente los volúmenes y redes de Docker y exponer las métricas de la webapp para Prometheus. En un entorno real resolvería esto mediante pipelines que ayuden a validar las configuraciones automáticamente, pruebas de integración en contenedores y el monitoreo de logs y métricas para detectar fallos tempranamente.

3. ¿Qué beneficio aporta la observabilidad en el ciclo DevOps?
La observabilidad permite detectar problemas antes de que impacten al usuario, facilita la optimización del rendimiento y proporciona datos confiables para la toma de decisiones mejorando la confiabilidad de los servicios acelerando la resolución de incidentes y fortalece la cultura DevOps al integrar monitoreo continuo en el ciclo de desarrollo.

#### url de User Management: https://3.144.135.185/
#### url de Prometheus: http://3.144.135.185:9090/
#### url de Grafana: http://3.144.135.185:3000/

### La estructura del proyecto MiniWebApp es la siguiente:

```bash
├───etc
│   └───nginx
│       ├───certs
│       └───conf.d
├───grafana
│   ├───dashboards
│   └───provisioning
├───prometheus
└───webapp
    ├───data
    ├───users
    │   ├───controllers
    │   │   └───__pycache__
    │   └───models
    │       └───__pycache__
    ├───web
    │   ├───static
    │   ├───templates
    │   └───__pycache__
    └───__pycache__
```

## ¿Cómo ejecutar la aplicación?
Para conectarse a la instancia EC2 donde se encuentra desplegada la aplicación, se ejecuta el siguiente comando (Reemplazando la ruta de la llave privada y la dirección IP pública por las suyas):
```bash
ssh -i /ruta/a/tu/llave.pem ubuntu@<IP_PUBLICA_EC2>
```

### Un ejemplo sería:
```bash
ssh -i ~/Downloads/mi_llave.pem ubuntu@3.144.135.185
```

### Levantar y acceder a la VM con Vagrant
```bash
vagrant up
vagrant ssh servidorWeb
```
## Evidencias del despliegue:

### Pequeña fracción del archivo docker-compose.yml
<img width="1453" height="938" alt="docker-compose" src="https://github.com/user-attachments/assets/2c778dd7-8c4d-4640-8a0a-e4dcc8539741" />

### Código de prometheus.yml
<img width="582" height="482" alt="prometheus" src="https://github.com/user-attachments/assets/d2f78acb-c970-4e7d-b810-c5b5f93b6956" />

### Dashboard propio
<img width="1918" height="867" alt="grafana - configuración propia" src="https://github.com/user-attachments/assets/c23314f0-e585-45dc-a877-bc3cf8d3a941" />

### Configuración de CPU y Memoria
<img width="1087" height="565" alt="cpu y memoria" src="https://github.com/user-attachments/assets/5d8ab743-c0ad-4b5f-901c-f51348aa7bb6" />

### Dashboard importado con ID 1860
<img width="1892" height="835" alt="grafana - configuración importada" src="https://github.com/user-attachments/assets/158c194d-1597-441a-b498-ad594f3e97a5" />

### Alertas de Prometheus
<img width="1895" height="870" alt="prometheus alertas" src="https://github.com/user-attachments/assets/f227a041-7111-4788-82e9-9600cff2b086" />

### Aplicativo web desde un dispositivo movil con https
![user management movil](https://github.com/user-attachments/assets/3d17d2a0-3470-4c40-83d7-fc5e285b3a67)

### Aplicativo web desde un computador con https
<img width="1917" height="941" alt="user management pc jpg" src="https://github.com/user-attachments/assets/0ef32088-79dc-4af1-9652-8ac98ded4963" />

### Puertos en AWS
<img width="1627" height="342" alt="puertos en aws" src="https://github.com/user-attachments/assets/cdf5fe57-219e-426c-b425-8f1f51105d3d" />

### Carga de MiniWebApp a Ubuntu
<img width="1487" height="763" alt="Carga de visual a ssh" src="https://github.com/user-attachments/assets/9e69f035-a9bd-4ed9-9855-a8e1b37e2712" />

### Verificación dentro de SSH
<img width="1520" height="222" alt="verificacion" src="https://github.com/user-attachments/assets/6ece7f9e-0197-4594-9696-eddc4ef6325a" />
