# Diffie-Hellman Key Exchange Implementation
# Author: Adrian Velasquez

import sys

import secrets

class DiffieHellman:
    def __init__(self, p: int = 23, g: int = 5):
        """
        p: large prime modulus
        g: generator (primitive root mod p)
        """
        self.p = p
        self.g = g
        self.private_key = None
        self.public_key = None

    def generate_private_key(self):
        """
        Generates a random private key for the Diffie-Hellman key exchange.
        The private key is a random integer in the range [2, p-1].
        :return: The generated private key, in integer format.
        """
        self.private_key = secrets.randbelow(self.p - 2) + 2
        return self.private_key

    def generate_public_key(self):
        """
        Generates the public key based on the private key, using the formula:
        public_key = g^private_key mod p
        :return: The generated public key, in integer format.
        """
        if self.private_key is None:
            raise ValueError("Private key not generated.")
        self.public_key = pow(self.g, self.private_key, self.p)
        return self.public_key

    def compute_shared_secret(self, other_public_key: int):
        """
        Computes the shared secret using the other party's public key and the private key, using the formula:
        shared_secret = other_public_key^private_key mod p
        :param other_public_key: The public key of the other party, in integer format.
        :return:
        """
        if self.private_key is None:
            raise ValueError("Private key not generated.")
        return pow(other_public_key, self.private_key, self.p)


def run():
    """
    Runs the Diffie-Hellman key exchange process based on the command-line arguments provided.
    :return: None
    """
    try:
        step = sys.argv[1]
        p = int(sys.argv[2])  # prime modulus
        g = int(sys.argv[3])  # generator

        df = DiffieHellman(p, g) # initialize DiffieHellman instance with the provided prime modulus and generator

        if step == '1':
            A = df.generate_private_key() # Private Key
            pk = df.generate_public_key()

            with open('private_k.txt', 'w') as f:
                f.write(str(A))
            print(">> Private key generated and saved to priv_k.txt")

            with open('public_k.txt', 'w') as f:
                f.write(str(pk))
            print(">> Public key generated and saved to pub_k.txt")

        elif step == '2':
            B = int(sys.argv[4])  # Bob's public key

            with open('private_k.txt', 'r') as f:
                A = int(f.read())  # Alice's private key

            df.private_key = A

            shared_secret = df.compute_shared_secret( B )

            with open('shared_secret.txt', 'w') as f:
                f.write(str(shared_secret))
            print(">> Shared secret computed and saved to shared_secret.txt")


    except Exception as e:
        print(f"Error: {e}")
        print("Usage:")
        print("  Step 1: Generate keys - python dh.py 1 <p> <g>")
        print("  Step 2: Compute shared secret - python dh.py 2 <p> <g> <other_public_key>")

if __name__ == '__main__':
    run()