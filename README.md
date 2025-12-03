# Chat-bidireccional
Es un chat bidireccional entre dos computadoras

# Que es este trabajo?
Es un chat entre dos computadoras, una computadora cuenta con el archivo del servidor y la otra cuenta con el archivo del cliente, aunque ambos pueden enviar mensajes por medio de la libreria socket la cual permite crear servidores para recibir o enviar datos

# Tecnologias usadas
Visual studio 
Libreria de threads
Libreria de socket

# Configuracion e instalacion
Si usted piensa revisar el chat desde su computador tiene que descargar ambos archivos pero si quiere comprobar la conexion de dos computadoras prosiga a darle a una el servidor y a la otra el cliente

# Uso de la aplicacion
---- Para uso de una sola computadora (de prueba):
Primero instale los dos archivos y abra ambos en visual studio

<img width="322" height="77" alt="image" src="https://github.com/user-attachments/assets/007290a0-4c1e-42ef-9af3-f66261a57101" />

una vez los tenga listos ejecute primero el servidor desde una terminal dedicada (Si usted inicia primero el cliente le dara error debido a que se va a intentar conectar a una red que no existe)

<img width="315" height="136" alt="image" src="https://github.com/user-attachments/assets/679fe9a1-2337-4879-98eb-093690db5f00" />

Cuando se ejecute el servidor le va a dar este mensaje lo cual significa que esta esperando una conexion y aqui es donde usted tendra que iniciar el cliente en otra terminal dedicada, a la hora de iniciar el cliente primero es importante definir un host valido, pero cual es un host valido? como usted muy probablemente vera en los archivos al descargarlos hay una variable llamada host en ambos archivos, sin embargo el del servidor viene como 0.0.0.0 y el del cliente esta vacio, el del servidor es 0.0.0.0 porque esto le da a al socket la indiacion de leer cualquier direccion valida que permita el computador del servidor pero el del cliente si o si tiene que ser una direccion valida, no existe direccion unica que pueda dejar, para todas las imagenes aqui use la direccion ip de mi computador pero obviamente esta no viene con los archivos, eso seria una pesima decision verdad? sin embargo para el usuario que busque usar este mini chat bidireccional lo unico que tendra que hacer es remplazar el valor vacio con la ip de su computador, para encontrarlo acceda a el simbolo del sistema en su computador y ejecute el comando "ipcongif" esto le dara las configuraciones de su ip, busque la opcion que diga ipv4 y rellene el campo con la direccion ahí, recuerdo ponerlo entre comillas.

Una vez el cliente este conectado le saltara el siguiente mensaje

<img width="291" height="145" alt="image" src="https://github.com/user-attachments/assets/9b2ccbec-bfe0-40d3-b951-fe0d3fe79673" />

esto simbolizara que efectivamente el cliente se ha conectado con el servidor y ahora el servidor tiene a un cliente

en los dos archivos una vez la conexion este lista se podra mandar un mensaje despues de la etiqueta "tu:", ahora si quiere probar solo mande un mensaje y presione enter, dependiendo del lugar donde se envia el mensaje al otro archivo llegara el mensaje escrito con la etiqueta de cliente o servidor.

<img width="413" height="125" alt="image" src="https://github.com/user-attachments/assets/866571e8-9283-4a1a-9e26-a9a557ef24ff" />

<img width="294" height="138" alt="image" src="https://github.com/user-attachments/assets/557e063d-0f6a-40d8-ba0d-ab6b6a74aa68" />

----Para uso de dos personas:
Primero decida el computador que sera servidor y el que sera cliente

Cuando lo haya decidido instale el respectivo archivo para computador y abralo en visual studio.

Despues inicie primero el servidor para empezar la espera del servidor desde el host 0.0.0.0, esta ip represeta la lectura de cualquier direccion valida del computador del servidor.
Despues del servidor ejecute el cliente pero no sin antes definir el host como una direccion valida del computdor servidor, para encontrar alguna direccion valida del servidor en el computador abra el simbolo del sistema y ejecute el comando "ipconfig", ahora busque cualquier direccion con la etiqueta ipv4 y coloquela en el host del cliente entre comillas

<img width="811" height="522" alt="image" src="https://github.com/user-attachments/assets/69e0747e-518e-46c3-b036-6ffe041fdd1a" />

esto es para que el cliente se conecte a una direccion valida del servidor, y como el servidor esta aceptando cualquier direccion que sea valida para el computador del servidor entonces no hay una sola ip estricta y se hace mas facil realizar la coneccion. 
Una vez todo listo ahora podra enviar y recibir mensajes entre dos diferentes computadores

<img width="413" height="125" alt="image" src="https://github.com/user-attachments/assets/866571e8-9283-4a1a-9e26-a9a557ef24ff" />

<img width="294" height="138" alt="image" src="https://github.com/user-attachments/assets/557e063d-0f6a-40d8-ba0d-ab6b6a74aa68" />


-------------------------------------
Como una pequeña indicacion, tenga en cuenta que a la hora de recibir un mensaje llegara por debajo del tu pero este no se repetira dando la ilusion de que se rompio el programa, este no es el caso ya que lo unico que paso es que el mensaje se interpuso en medio del indicador de mensaje por lo que usted aun podra seguir siendo capaz de escribir mensajes y enviarlos.

# Licencia

Este proyecto es de código abierto y está disponible para el uso publico

Autor: Diego Armando Pérez Solano 
Fecha de creación: 2 de diciembre de 2025 

