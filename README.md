# La Méthode d'Euler — Discrétisation d'une équation différentielle

> Cours destiné aux étudiants de 2ᵉ année Data / IA

---

## 1. Le problème : du continu au discret

En mathématiques, une **équation différentielle ordinaire (EDO)** exprime une relation entre une fonction et sa dérivée :

```
f'(x) = g(x, f(x))
```

La solution est une fonction continue. Or un ordinateur ne peut manipuler que des valeurs **discrètes** (une liste de nombres, pas une courbe infinie).

L'idée de la **discrétisation** est de remplacer la courbe continue par une suite de points espacés d'un pas `h` :

```
x₀, x₁ = x₀ + h, x₂ = x₀ + 2h, ..., xₙ = x₀ + n·h
```

Et de calculer une valeur approchée `fₙ ≈ f(xₙ)` en chaque point.

---

## 2. L'approximation de la dérivée

La dérivée est définie comme une limite :

```
f'(x) = lim_{h→0}  [f(x+h) - f(x)] / h
```

Si `h` est **petit mais non nul**, on obtient une approximation :

```
f'(x) ≈ [f(x+h) - f(x)] / h
```

En réarrangeant :

```
f(x+h) ≈ f(x) + h · f'(x)
```

C'est la **formule d'Euler** (aussi appelée développement de Taylor au 1er ordre).

---

## 3. La formule d'Euler explicite

En notation indicielle, si on connaît `fₙ = f(xₙ)`, on peut calculer le point suivant :

```
f_{n+1} = fₙ + h · f'(xₙ)
```

Avec l'EDO `f'(x) = g(x, f(x))`, cela donne :

```
f_{n+1} = fₙ + h · g(xₙ, fₙ)
```

On part d'une **condition initiale** `f(x₀) = f₀` et on avance pas à pas.

---

## 4. Application : résoudre `f'(x) = f(x)`

### Équation et solution exacte

On cherche la fonction telle que sa dérivée est égale à elle-même, avec `f(0) = 1`.

La solution analytique est connue : **`f(x) = eˣ`**.

### Application de la formule d'Euler

Ici `g(x, f) = f`, donc :

```
f_{n+1} = fₙ + h · fₙ  =  (1 + h) · fₙ
```

Avec `h = 0.1` et `f₀ = 1`, les premiers points sont :

| n  | xₙ  | fₙ (Euler)       | eˣⁿ (exact)      |
|----|-----|------------------|------------------|
| 0  | 0.0 | 1.0000           | 1.0000           |
| 1  | 0.1 | 1.1000           | 1.1052           |
| 2  | 0.2 | 1.2100           | 1.2214           |
| 3  | 0.3 | 1.3310           | 1.3499           |
| 5  | 0.5 | 1.6105           | 1.6487           |
| 10 | 1.0 | 2.5937           | 2.7183           |

On voit que l'erreur **s'accumule** au fil des itérations.

---

## 5. Le code Python décrypté

```python
h = 0.1
x_start, x_end = 0, 5

X = [x_start]   # liste des xₙ
F = [1]          # f₀ = 1 (condition initiale)

number_points = int((x_end - x_start) / h)

for index_point in range(0, number_points):
    x_value = x_start + index_point * h   # xₙ = x₀ + n·h
    f_value = (1 + h) * F[-1]            # f_{n+1} = (1+h)·fₙ

    X.append(x_value)
    F.append(f_value)
```

| Ligne de code               | Formule mathématique         |
|-----------------------------|------------------------------|
| `x_value = x_start + n * h` | `xₙ = x₀ + n·h`             |
| `f_value = (1 + h) * F[-1]` | `f_{n+1} = (1 + h) · fₙ`   |
| `F[-1]`                     | `fₙ` (dernier point calculé) |

La liste `F_real_values` contient les valeurs exactes `eˣ` pour comparer visuellement les deux courbes.

---

## 6. Le pas `h` : précision vs coût

Le paramètre `h` contrôle le compromis entre **précision** et **temps de calcul** :

| h       | Nombre de points (sur [0,5]) | Précision         |
|---------|-------------------------------|-------------------|
| 1.0     | 5                             | Très faible       |
| 0.1     | 50                            | Faible (valeur du code) |
| 0.01    | 500                           | Bonne             |
| 0.001   | 5 000                         | Très bonne        |

> Essayez de changer `h` dans le code pour observer l'impact sur le graphe.

---

## 7. Résumé

```
Donnée : f'(x) = g(x, f),   f(x₀) = f₀

Algorithme d'Euler :
  Pour n = 0, 1, 2, ... :
      xₙ = x₀ + n·h
      f_{n+1} = fₙ + h · g(xₙ, fₙ)
```

La méthode d'Euler est la plus simple des méthodes de résolution numérique d'EDO. Elle sert de base pour comprendre des méthodes plus précises comme **Runge-Kutta** (RK4), que vous verrez par la suite.

---

## 8. Pour aller plus loin

- Modifier l'EDO : essayez `f'(x) = -f(x)` (décroissance exponentielle)
- Réduire `h` et observer la convergence vers la solution exacte
- Mesurer l'erreur absolue `|fₙ - eˣⁿ|` à chaque pas et la tracer
