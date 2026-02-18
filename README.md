# Diffie Hellman Key Exchange

## Miembros del grupo

| Nombre             | Código    | Correo electrónico           |
|--------------------|-----------|------------------------------|
| Adrian Velasquez   | 202222737 | a.velasquezs@uniandes.edu.co |
| Andres Botero Ruiz | 202223503 | a.boteror@uniandes.edu.co    |
| Sergio Castaño     | 202310390 | sa.castanoa1@uniandes.edu.co |

## Descripción del programa
En este repositorio encuentra el código para ejecutar el algoritmo de intercambio de claves Diffie Hellman.

## Uso del código

Paso 1: Ejecutar el siguiente comando para generar la llave pública y privada de cada usuario:
```zsh
python3 dh.py 1 <p> <g>
```

Paso 2: Compartir la llave pública con el otro usuario. El mecanismo no importa siempre y cuando quede 
registrado en un archivo

Paso 2: Ejecutar el siguiente comando para generar la llave compartida de cada usuario:
```zsh
python3 dh.py 2 <p> <g> <llave>
```

## Ejemplo de uso

Asumiendo que se está corriendo desde `~/`, que p=23 y g=5, el comando para generar la llave pública y privada del usuario A sería:

### Generar la llave pública y privada del usuario A
```zsh
python3 dh.py 1 23 5
```
El resultado es un par de archivos, `public_k.txt` y `private_k.txt`, que contienen la llave pública y privada respectivamente, y se guardarán en `~/`.

### Generar la llave compartida
Se asume que el usuario B compartió su llave pública con el usuario A y que esta se encuentra en `~/public_k_B.txt`. El comando para generar la llave compartida del usuario A sería:

```zsh
python3 dh.py 2 23 5 ~/public_k_B.txt
```
El resultado es un archivo `shared_k.txt` que contiene la llave compartida y se guardará en `~/`. El usuario B también debe ejecutar el mismo comando pero con la llave pública del usuario A para generar la misma llave compartida.