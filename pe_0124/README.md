# Ordered Radicals
### Problem 0124

The radical of $n$, $\operatorname{rad}(n)$, is the product of the distinct prime factors of $n$. For example, $504 = 2^3 \times 3^2 \times 7$, so $\operatorname{rad}(504) = 2 \times 3 \times 7 = 42$.

If we calculate $\operatorname{rad}(n)$ for $1 \le n \le 10$, then sort them on $\operatorname{rad}(n)$, and sorting on $n$ if the radical values are equal, we get:

<table>
<tr>
   <th colspan="2">Unsorted</th>
   <td> </td>
   <th colspan="3">Sorted</th>
</tr>
<tr>
   <th><i>n</i></th>
   <th>rad(<i>n</i>)</th>
   <td> </td>
   <th><i>n</i></th>
   <th>rad(<i>n</i>)</th>
   <th>k</th>
</tr>
<tr>
   <td>1</td><td>1</td>
   <td> </td>
   <td>1</td><td>1</td><td>1</td>
</tr>
<tr>
   <td>2</td><td>2</td>
   <td> </td>
   <td>2</td><td>2</td><td>2</td>
</tr>
<tr>
   <td>3</td><td>3</td>
   <td> </td>
   <td>4</td><td>2</td><td>3</td>
</tr>
<tr>
   <td>4</td><td>2</td>
   <td> </td>
   <td>8</td><td>2</td><td>4</td>
</tr>
<tr>
   <td>5</td><td>5</td>
   <td> </td>
   <td>3</td><td>3</td><td>5</td>
</tr>
<tr>
   <td>6</td><td>6</td>
   <td> </td>
   <td>9</td><td>3</td><td>6</td>
</tr>
<tr>
   <td>7</td><td>7</td>
   <td> </td>
   <td>5</td><td>5</td><td>7</td>
</tr>
<tr>
   <td>8</td><td>2</td>
   <td> </td>
   <td>6</td><td>6</td><td>8</td>
</tr>
<tr>
   <td>9</td><td>3</td>
   <td> </td>
   <td>7</td><td>7</td><td>9</td>
</tr>
<tr>
   <td>10</td><td>10</td>
   <td> </td>
   <td>10</td><td>10</td><td>10</td>
</tr>
</table>

Let $E(k)$ be the $k$-th element in the sorted $n$ column; for example, $E(4) = 8$ and $E(6) = 9$.

If $\operatorname{rad}(n)$ is sorted for $1 \le n \le 100000$, find $E(10000)$.


# Solutions

## Solution 1

For this problem, we can just find the radicals of all numbers up to `limit = 100000` and then sort them, to finally find $E(k)$.

We can calculate the radicals of numbers up to `limit` by using an approach similar to a sieve:

```py
def radical_sieve(n: int) -> int:
    """
    Find the radical of integers up to a number. It works in a similar
    way as a sieve of eratosthenes
    """
    primes = sieve_of_eratosthenes(n)

    # Edge cases
    if n <= 1:
        return [0, 1]
    
    if n == 2:
        return [0, 1, 2]

    # Initialize sieve
    sieve = [0, 1] + [1] * (n-1)
    
    for p in primes:
        # Every p-th number, multiply its radical by p
        for idx in range(p, n+1, p):
            sieve[idx] *= p

    return sieve
```

With this, our solution just becomes:

```py
@timer
def solution_1(limit: int, k: int) -> int:

    # Get radicals
    radicals = radical_sieve(limit)

    # Make table with (radical, n) for each row.
    table = list(zip(radicals, [*range(limit+1)]))
    table.sort()

    # Return radical of k-th element in the table
    return table[k][1]
```

# Helpful Links

- [Sieve of eratosthenes](https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes)
- [Radical of an integer](https://en.wikipedia.org/wiki/Radical_of_an_integer)
