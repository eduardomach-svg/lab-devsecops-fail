	import os
	
	# ERRO DE SEGURANÇA: Chave de API exposta diretamente no código (Secret Leak)
	AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
	AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
	
	def main():
	    print("Iniciando aplicação extremamente insegura...")
	    print(f"Conectando na AWS com a chave: {AWS_ACCESS_KEY_ID}")
	
	if __name__ == "__main__":
	    main()