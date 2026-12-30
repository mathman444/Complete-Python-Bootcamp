# Test importing functions from the custom package and its subpackage
from package.maths import addition, subtraction
from package.subpackages.mult import multiply

print(addition(2, 3))
print(subtraction(4, 3))
print(multiply(4, 5))
