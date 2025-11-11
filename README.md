# Parcial 02 Sebastián Castaño

# ¿Cómo modificaría si me tuviera que comunicar con otro servicio que almacene el historial? 
Mantendría el servicio actual que tengo, pero le modifcaría para que luego de recibir el número, realice una petición post hacia un servicio que cree que guarde el historial. Esta petición post pasaría la información actual de mi servicio, número recibido, factorial y paridad, además de agregarle timestamp para poder almacenar en la base de datos. 