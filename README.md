# MiniWebApp - Servicios Telemáticos

Este repositorio contiene el trabajo final de MiniWebApp de Gestión de Usuarios que ha sido desplegada usando **Docker**, **AWS EC2**, y un monitoreo con **Prometheus** y **Grafana**

1. ¿Qué aprendió al integrar Docker, AWS y Prometheus?
Aprendí a desplegar aplicaciones completas utilizando contenedores con Docker, a levantar instancias en un servidor gracias a AWS, monitorear métricas de sistema y aplicación con Prometheus pudiendo comprender cómo es que estas herramientas permiten automatizar los despliegues, mantener la consistencia en los entornos y obtener información en tiempo real sobre el comportamiento de una aplicación.

2. ¿Qué fue lo más desafiante y cómo lo resolvería en un entorno real?
Lo más dificil fue configurar correctamente los volúmenes y redes de Docker y exponer las métricas de la webapp para Prometheus. En un entorno real resolvería esto mediante pipelines que ayuden a validar las configuraciones automáticamente, pruebas de integración en contenedores y el monitoreo de logs y métricas para detectar fallos tempranamente.

3. ¿Qué beneficio aporta la observabilidad en el ciclo DevOps?
La observabilidad permite detectar problemas antes de que impacten al usuario, facilita la optimización del rendimiento y proporciona datos confiables para la toma de decisiones mejorando la confiabilidad de los servicios acelerando la resolución de incidentes y fortalece la cultura DevOps al integrar monitoreo continuo en el ciclo de desarrollo.

## ¿Cómo ejecutar la aplicación?

### Levantar y acceder a la VM con Vagrant
```bash
vagrant up
vagrant ssh servidorWeb

url de User Management: https://3.144.135.185/
url de Prometheus: http://3.144.135.185:9090/query
url de Grafana: http://3.144.135.185:3000/?orgId=1&from=now-6h&to=now&timezone=browser
