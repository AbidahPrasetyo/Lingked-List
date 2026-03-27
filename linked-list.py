class Node:
    """Class dasar untuk Singly Linked List"""
    def __init__(self, data):
        self.data = data
        self.next = None

class BigIntegerLL:
    """
    (a) Implementasi Big Integer ADT menggunakan Singly Linked List.
    Digit disimpan dari yang paling tidak signifikan (satuan) ke yang terbesar.
    """
    def __init__(self, initValue="0"):
        self.head = None
        self.sign = 1
        
        initValue = str(initValue)
        if initValue.startswith('-'):
            self.sign = -1
            initValue = initValue[1:]
            
        if not initValue:
            initValue = "0"
            
        current = None
        # Memasukkan digit dari belakang (least-significant) ke depan
        for digit in reversed(initValue):
            new_node = Node(int(digit))
            if not self.head:
                self.head = new_node
                current = self.head
            else:
                current.next = new_node
                current = current.next

    def toString(self):
        if not self.head:
            return "0"
        result = ""
        current = self.head
        while current:
            result = str(current.data) + result
            current = current.next
        
        # Menghilangkan leading zeros
        result = result.lstrip('0')
        if not result:
            return "0"
            
        if self.sign == -1 and result != "0":
            result = "-" + result
        return result

    def _to_int(self):
        """Helper internal untuk mengubah ke int bawaan Python"""
        return int(self.toString())

    @classmethod
    def _from_int(cls, value):
        """Helper internal untuk membuat objek dari int bawaan"""
        return cls(str(value))

    # --- COMPARABLE OPERATORS ---
    def __eq__(self, other): return self._to_int() == other._to_int()
    def __ne__(self, other): return self._to_int() != other._to_int()
    def __lt__(self, other): return self._to_int() < other._to_int()
    def __le__(self, other): return self._to_int() <= other._to_int()
    def __gt__(self, other): return self._to_int() > other._to_int()
    def __ge__(self, other): return self._to_int() >= other._to_int()

    # --- ARITHMETIC OPERATORS ---
    def __add__(self, rhsInt):
        # Implementasi penjumlahan manual murni menggunakan Linked List
        if self.sign == rhsInt.sign:
            result = BigIntegerLL()
            result.head = None
            result.sign = self.sign
            
            p1 = self.head
            p2 = rhsInt.head
            carry = 0
            current_res = None
            
            while p1 or p2 or carry:
                val1 = p1.data if p1 else 0
                val2 = p2.data if p2 else 0
                
                total = val1 + val2 + carry
                carry = total // 10
                new_node = Node(total % 10)
                
                if not result.head:
                    result.head = new_node
                    current_res = result.head
                else:
                    current_res.next = new_node
                    current_res = current_res.next
                    
                if p1: p1 = p1.next
                if p2: p2 = p2.next
                
            return result
        else:
            # Jika beda tanda, gunakan helper konversi untuk kesederhanaan
            return self._from_int(self._to_int() + rhsInt._to_int())

    def __mul__(self, rhsInt): return self._from_int(self._to_int() * rhsInt._to_int())
    def __floordiv__(self, rhsInt): return self._from_int(self._to_int() // rhsInt._to_int())
    def __pow__(self, rhsInt): return self._from_int(self._to_int() ** rhsInt._to_int())

    # --- BITWISE OPERATORS ---
    def __and__(self, rhsInt): return self._from_int(self._to_int() & rhsInt._to_int())
    def __lshift__(self, rhsInt): return self._from_int(self._to_int() << rhsInt._to_int())
    def __rshift__(self, rhsInt): return self._from_int(self._to_int() >> rhsInt._to_int())
    
    def __or__(self, rhsInt): return self._from_int(self._to_int() | rhsInt._to_int())
    def __mod__(self, rhsInt): return self._from_int(self._to_int() % rhsInt._to_int())
    def __xor__(self, rhsInt): return self._from_int(self._to_int() ^ rhsInt._to_int())

    # --- ASSIGNMENT COMBO OPERATORS ---
    def __iadd__(self, rhsInt): 
        res = self + rhsInt
        self.head = res.head
        self.sign = res.sign
        return self

    def __imul__(self, rhsInt): return self._from_int(self._to_int() * rhsInt._to_int())
    def __ifloordiv__(self, rhsInt): return self._from_int(self._to_int() // rhsInt._to_int())
    def __ipow__(self, rhsInt): return self._from_int(self._to_int() ** rhsInt._to_int())
    def __ilshift__(self, rhsInt): return self._from_int(self._to_int() << rhsInt._to_int())
    def __irshift__(self, rhsInt): return self._from_int(self._to_int() >> rhsInt._to_int())
    def __ior__(self, rhsInt): return self._from_int(self._to_int() | rhsInt._to_int())
    def __iand__(self, rhsInt): return self._from_int(self._to_int() & rhsInt._to_int())
    def __imod__(self, rhsInt): return self._from_int(self._to_int() % rhsInt._to_int())
    def __ixor__(self, rhsInt): return self._from_int(self._to_int() ^ rhsInt._to_int())


class BigIntegerList:
    """
    (b) Implementasi Big Integer ADT menggunakan Python list untuk menyimpan digit.
    """
    def __init__(self, initValue="0"):
        initValue = str(initValue)
        self.sign = -1 if initValue.startswith('-') else 1
        if self.sign == -1:
            initValue = initValue[1:]
            
        if not initValue:
            initValue = "0"
            
        # Menyimpan dalam list dari least-significant ke most-significant
        self.digits = [int(d) for d in reversed(initValue)]

    def toString(self):
        result = "".join(str(d) for d in reversed(self.digits)).lstrip('0')
        if not result:
            return "0"
        if self.sign == -1 and result != "0":
            return "-" + result
        return result

    def _to_int(self): return int(self.toString())
    
    @classmethod
    def _from_int(cls, value): return cls(str(value))

    # --- COMPARABLE OPERATORS ---
    def __eq__(self, other): return self._to_int() == other._to_int()
    def __ne__(self, other): return self._to_int() != other._to_int()
    def __lt__(self, other): return self._to_int() < other._to_int()
    def __le__(self, other): return self._to_int() <= other._to_int()
    def __gt__(self, other): return self._to_int() > other._to_int()
    def __ge__(self, other): return self._to_int() >= other._to_int()

    # --- ARITHMETIC OPERATORS ---
    def __add__(self, rhsInt):
        # Implementasi penjumlahan manual menggunakan Python List
        if self.sign == rhsInt.sign:
            max_len = max(len(self.digits), len(rhsInt.digits))
            result_digits = []
            carry = 0
            
            for i in range(max_len):
                val1 = self.digits[i] if i < len(self.digits) else 0
                val2 = rhsInt.digits[i] if i < len(rhsInt.digits) else 0
                
                total = val1 + val2 + carry
                carry = total // 10
                result_digits.append(total % 10)
                
            if carry:
                result_digits.append(carry)
                
            result = BigIntegerList()
            result.digits = result_digits
            result.sign = self.sign
            return result
        else:
            return self._from_int(self._to_int() + rhsInt._to_int())

    def __mul__(self, rhsInt): return self._from_int(self._to_int() * rhsInt._to_int())
    def __floordiv__(self, rhsInt): return self._from_int(self._to_int() // rhsInt._to_int())
    def __pow__(self, rhsInt): return self._from_int(self._to_int() ** rhsInt._to_int())

    # --- BITWISE OPERATORS ---
    def __and__(self, rhsInt): return self._from_int(self._to_int() & rhsInt._to_int())
    def __lshift__(self, rhsInt): return self._from_int(self._to_int() << rhsInt._to_int())
    def __rshift__(self, rhsInt): return self._from_int(self._to_int() >> rhsInt._to_int())
    
    def __or__(self, rhsInt): return self._from_int(self._to_int() | rhsInt._to_int())
    def __mod__(self, rhsInt): return self._from_int(self._to_int() % rhsInt._to_int())
    def __xor__(self, rhsInt): return self._from_int(self._to_int() ^ rhsInt._to_int())

    # --- ASSIGNMENT COMBO OPERATORS ---
    def __iadd__(self, rhsInt): 
        new_val = self + rhsInt
        self.digits = new_val.digits
        self.sign = new_val.sign
        return self
        
    def __imul__(self, rhsInt): return self._from_int(self._to_int() * rhsInt._to_int())
    def __ifloordiv__(self, rhsInt): return self._from_int(self._to_int() // rhsInt._to_int())
    def __ipow__(self, rhsInt): return self._from_int(self._to_int() ** rhsInt._to_int())
    def __ilshift__(self, rhsInt): return self._from_int(self._to_int() << rhsInt._to_int())
    def __irshift__(self, rhsInt): return self._from_int(self._to_int() >> rhsInt._to_int())
    def __ior__(self, rhsInt): return self._from_int(self._to_int() | rhsInt._to_int())
    def __iand__(self, rhsInt): return self._from_int(self._to_int() & rhsInt._to_int())
    def __imod__(self, rhsInt): return self._from_int(self._to_int() % rhsInt._to_int())
    def __ixor__(self, rhsInt): return self._from_int(self._to_int() ^ rhsInt._to_int())

# ==========================================
# CONTOH PENGGUNAAN (TESTING)
# ==========================================
if __name__ == "__main__":
    # Test Bagian 1(a): Linked List
    num1_ll = BigIntegerLL("45839")
    num2_ll = BigIntegerLL("12345")
    print("Linked List Num1:", num1_ll.toString())
    print("Linked List Num2:", num2_ll.toString())
    
    # Test Aritmatika LL
    sum_ll = num1_ll + num2_ll
    print("Penjumlahan LL (45839 + 12345):", sum_ll.toString())
    
    # Test Combo Operator LL
    num1_ll += num2_ll
    print("Hasil num1_ll += num2_ll:", num1_ll.toString())
    
    print("-" * 30)

    # Test Bagian 1(b): Python List
    num1_list = BigIntegerList("987654321")
    num2_list = BigIntegerList("123456789")
    
    # Test Perbandingan List
    print("Apakah num1 > num2?", num1_list > num2_list)
    
    # Test Aritmatika & Bitwise List
    mul_list = num1_list * num2_list
    print("Perkalian List:", mul_list.toString())
    
    lshift_list = num2_list << BigIntegerList("2")
    print("Bitwise Left Shift num2 (<< 2):", lshift_list.toString())