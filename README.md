# 🏰 El Reino de los Números Infiltrados

## 📜 Descripción
En el Reino de los Números, los **primos** son ciudadanos nobles y los números compuestos son infiltrados.  
La misión es contar cuántos primos hay en un rango `[L, R]` para varias consultas.

- `1 <= L <= R <= 10^6`
- El número **1** no es primo.
- La entrada finaliza con `0 0`.

```
pref[i] = cantidad de primos desde 1 hasta i
```

Para cada consulta `(L, R)`:

- Si `L > 1` → `respuesta = pref[R] - pref[L - 1]`
- Si `L = 1` → `respuesta = pref[R]`

Esto permite responder **en O(1)** cada consulta después del preprocesamiento.

---

## ⏱ Complejidad
| Fase                | Complejidad |
|---------------------|-------------|
| Preprocesamiento    | O(N log log N) |
| Respuesta por query | O(1)        |
| Memoria             | O(N)        |

---

## 📥 Entrada de ejemplo
```
1 10
10 20
100 200
0 0
```

## 📤 Salida de ejemplo
```
4
4
21
```
