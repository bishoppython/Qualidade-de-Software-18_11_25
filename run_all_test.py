import unittest
import logging
from datetime import datetime

# -------------------------
# CONFIGURAÇÃO DO LOGGER
# -------------------------

# Nome do arquivo de log
log_filename = "test_results.log"

logging.basicConfig(
    filename=log_filename,
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# Registrar início dos testes
logging.info("=" * 60)
logging.info("📌 INÍCIO DA EXECUÇÃO DOS TESTES")
logging.info("=" * 60)
logging.info(f"Data de execução: {datetime.now()}")


# -------------------------
# RUNNER DE TESTES
# -------------------------

if __name__ == "__main__":

    loader = unittest.TestLoader()
    suite = loader.discover("./Tests")

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Mensagens no terminal
    print("\n" + "=" * 60)

    # Registrar no log: resumo
    logging.info("\n" + "=" * 60)
    logging.info("📌 RESUMO DOS TESTES")
    logging.info("=" * 60)

    # Se tudo passou
    if result.wasSuccessful():
        mensagem = "🎉 TODOS OS TESTES PASSARAM COM SUCESSO!"
        print(mensagem)
        logging.info(mensagem)
    else:
        mensagem = "❌ ALGUNS TESTES FALHARAM OU GERARAM ERROS."
        print(mensagem)
        logging.warning(mensagem)

        # Registrar falhas
        if result.failures:
            print("\n🔍 FALHAS ENCONTRADAS:")
            logging.warning("🔍 FALHAS ENCONTRADAS:")
            for test, msg in result.failures:
                print(f"\n➡️ Teste: {test}")
                print(msg)
                logging.warning(f"Falha no teste: {test}")
                logging.warning(msg)

        # Registrar erros
        if result.errors:
            print("\n⚠️ ERROS ENCONTRADOS:")
            logging.error("⚠️ ERROS ENCONTRADOS:")
            for test, msg in result.errors:
                print(f"\n➡️ Erro no teste: {test}")
                print(msg)
                logging.error(f"Erro no teste: {test}")
                logging.error(msg)

    print("=" * 60)

    # Finalizar log
    logging.info("=" * 60)
    logging.info("🏁 FIM DA EXECUÇÃO DOS TESTES")
    logging.info("=" * 60)