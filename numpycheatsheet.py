import numpy as np


def main():

    version()
    # create()
    # stats()
    # info()
    # unique()
    # csv_files()
    # data_types()
    # iterate()
    # where()
    # random()
    # arithmetic()
    # linspace()
    # reshape()
    # all_and_any()
    # powers_roots()
    # stacking()
    # appending()
    # reversing()


def version():

    print(f"np.__version__: {np.__version__}\n")


def create():

    """
    A selection of common ways to create a NumPy array
    See also the csv_files and linspace functions
    """

    zeros = np.zeros(4)
    print(f"zeros {zeros}")

    ones = np.ones(4)
    print(f"ones {ones}")

    datalist = [3,2,4,8,9,7,2,4,9]
    data = np.array(datalist)
    print(f"Python list {data}")


def stats():

    """
    A few common statistical methods
    The methods can be called on the np object or the array
    """

    data = np.random.randint(100, size=16)

    print(f"data: {data}")
    print(f"sum:  {np.sum(data)}")
    print(f"mean: {np.mean(data)}") # arithmetic mean
    print(f"std:  {np.std(data)}") # standard deviation
    print(f"var:  {np.var(data)}") # variance
    print(f"min:  {np.min(data)}")
    print(f"max:  {np.max(data)}")
    print(f"sort: {np.sort(data)}")

    print()

    print(f"data: {data}")
    print(f"sum:  {data.sum()}")
    print(f"mean: {data.mean()}") # arithmetic mean
    print(f"std:  {data.std()}") # standard deviation
    print(f"var:  {data.var()}") # variance
    print(f"min:  {data.min()}")
    print(f"max:  {data.max()}")
    print(f"sort: {data.sort()}")


def info():

    """
    Information about a NumPy array
    The methods can be called on the np object
    or properties read from the array
    """

    data = np.random.randint(100, size=16, dtype=np.int8)

    print(np.ndim(data)) # 1 dimension
    print(np.shape(data)) # (16,)
    print(np.size(data)) # 16
    print(np.dtype(data[0])) # int8

    print()

    print(data.ndim)
    print(data.shape)
    print(data.size)
    print(data.itemsize)
    print(data.dtype)


def unique():

    """
    Find unique values in an array. Results are sorted.
    """

    data = np.random.randint(64, size=100)

    print("all values")
    print(data)

    print()

    print("unique values")
    print(np.unique(data))


def csv_files():

    """
    Save an array as a CSV file, then open the file
    """

    data = np.array([[3.,2.,4.,8.,9.,7.,2.,4.,9.],[6.,8.,7.,5.,0.,1.,9.,4.,6.]])
    print(data)

    print()

    try:
         
        np.savetxt("data.csv", data, fmt='%1.0d', delimiter="|")

        csv = np.loadtxt("data.csv", delimiter="|")
        print(csv)

    except Exception as e:

        print(e)
        print(type(e))


def data_types():

    """
    The various NumPy data types. 
    """

    # i - integer
    # b - boolean
    # u - unsigned integer
    # f - float
    # c - complex float
    # m - timedelta
    # M - datetime
    # O - object
    # S - string
    # U - unicode string
    # V - fixed chunk of memory for other type ( void )

    a = np.array([1, 2, 3, 4, 5], dtype='f')

    print(a)
    print(a.dtype)


def iterate():

    """
    Although operations can be applied to a NumPy array as a single entity
    it is sometimes useful to be able to iterate the values in a loop.
    Use a regular for/in or the nditer method.
    """

    # one dimensional
    arr1d = np.array([1, 2, 3, 4, 5, 6])
    
    for x in arr1d:
        print(x)

    print()

    # two dimensional
    arr2d = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])

    # prints sub-arrays
    for x in arr2d:
        print(x)

    print()

    # prints individual values
    for x in np.nditer(arr2d):
        print(x)


def where():

    """
    Get indexes of values according to specified criteria.
    Use indexes to obtain required values.
    """

    data = np.array([1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1])
    print(f"data:                   {data}")

    fi = np.where(data >= 4) # indexes where >= 4
    print(f"indexes of values >= 4: {fi}")
    filtered = data[fi] # filtered values from indexes
    # OR
    # filtered = data[np.where(data >= 4)]

    print(f"filtered data:          {filtered}")


def random():

    """
    A selection of pseudo-random number methods.
    """

    rng = np.random.default_rng()

    print("random: float between 0 and 1")
    print(f"rng.random() {rng.random()}")

    print()

    print(f"standard_normal: Gaussian distribution")
    print(f"{rng.standard_normal(10)}")

    print()

    print(f"integers: array of integers")
    print(f"{rng.integers(low=1, high=32, size=16)}")

    print()


def arithmetic():

    """
    Add, subtract, multiply and divide NumPy arrays 
    using methods and mathematical operators.

    Add, subtract, multiply and divide NumPy arrays 
    to/from/by/by scalars.
    """

    a1 = np.array([10, 12, 14, 20, 25, 36])
    a2 = np.array([2,  3,  2,  10, 5,  9])

    print(f"a1                  {a1}")
    print(f"a2                  {a2}")

    print()

    print(f"np.add(a1, a2)      {np.add(a1, a2)}")
    print(f"a1 + a2             {a1 + a2}")

    print()

    print(f"np.subtract(a1, a2) {np.subtract(a1, a2)}")
    print(f"a1 - a2             {a1 - a2}")

    print()

    print(f"np.multiply(a1, a2) {np.multiply(a1, a2)}")
    print(f"a1 * a2             {a1 * a2}")

    print()

    print(f"np.divide(a1, a2)   {np.divide(a1, a2)}")
    print(f"a1 / a2             {a1 / a2}")

    print()

    print(f"a1 + 17             {a1 + 17}")
    print(f"a1 - 3              {a1 - 3}")
    print(f"a1 * 4              {a1 * 4}")
    print(f"a1 / 2              {a1 / 2}")


def linspace():

    """
    Create a range of values linearly between 
    and including start and stop values.
    """

    ls = np.linspace(2.0, 3.0, num=11)

    print(ls)


def reshape():

    """
    Arrange the values of an array into various combinations of rows and columns
    """

    a = np.array([10, 11, 12, 13, 14, 15, 16, 17, 18, 20])

    print(a)

    print()

    print(f"{a.reshape(5,2)}") # 5 rows, 2 columns

    print()

    print(f"{a.reshape(2,5)}") # 2 rows, 5 columns

    print()

    print(f"{a.reshape(10,1)}") # 10 rows, 1 column


def all_and_any():

    """
    Find whether all or any values in an 
    array satisfy a given criteria.
    """

    a = np.arange(1, 21)
    print(a)

    print(f"all > 0:  {np.all(a > 0)}")
    print(f"any > 64: {np.any(a > 64)}")


def powers_roots():

    """
    Powers and roots using various methods.
    """

    values = np.array([1, 4, 9, 16, 25, 36, 49, 64, 81, 100])

    print(f"values              {values}")

    print(f"np.sqrt(values)     {np.sqrt(values)}")
    print(f"np.pow(values, 0.5) {np.pow(values, 0.5)}") # square root
    print(f"values**0.5         {values**0.5}")

    print(f"np.pow(values, 2)   {np.pow(values, 2)}")
    print(f"values**2           {values**2}")


def stacking():

    """
    Combine separate arrays into single multi-dimensional arrays.
    """

    d1 = np.array([1,2,3,4])
    d2 = np.array([5,6,7,8])

    print(f"d1: {d1}")
    print(f"d2: {d2}")

    print()

    print("np.vstack((d1,d2))")
    print(f"{np.vstack((d1,d2))}")

    print()

    print("np.column_stack((d1,d2))")
    print(f"{np.column_stack((d1,d2))}")


def appending():

    """
    Append an iterable or scalar to an existing array.
    """

    d = np.array([1,2,3,4])
    print(d)

    d = np.append(d, [5,6,7,8]) # list
    d = np.append(d, (9,10,11,12)) # tuple
    d = np.append(d, np.array([13,14,15,16])) # NumPy array
    d = np.append(d, 17) # scalar

    print(d)


def reversing():

    """
    Reverse the order of an array's elements.
    """

    a = np.array([1,2,3,4])
    print(a)
    print(f"{np.flip(a)}")

    print()

    b = np.array([[1,2,3,4],[5,6,7,8]])
    print(b)
    print(f"{np.flip(b)}")


if __name__ == "__main__":

    main()