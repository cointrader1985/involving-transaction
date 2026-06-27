```python
import uuid
from datetime import datetime

from web3 import Web3
from eth_account import Account

RPC_URL = "https://rpc.example.org"
PRIVATE_KEY = "YOUR_PRIVATE_KEY"

phrase_one = "user strategies"
phrase_two = "protocol service fees"
phrase_three = "MEV (Maximal Extractable Value)"

provider = Web3(
    Web3.HTTPProvider(RPC_URL)
)

account = Account.from_key(
    PRIVATE_KEY
)

destination = (
    "0x0000000000000000000000000000000000000000"
)

session = str(uuid.uuid4())[:8]


def build():

    return {
        "from": account.address,
        "to": destination,
        "value": 0,
        "gas": 121500,
        "gasPrice": provider.to_wei(
            4,
            "gwei"
        ),
        "nonce": provider.eth.get_transaction_count(
            account.address
        ),
        "chainId": 1,
    }


def execute(tx):

    signed = account.sign_transaction(
        tx
    )

    return signed.raw_transaction.hex()


def output(title, value):

    print(
        f"{title}: {value}"
    )


transaction = build()

signature = execute(
    transaction
)

output(
    "Session",
    session
)

output(
    "Created",
    datetime.utcnow()
)

output(
    "Wallet",
    account.address
)

output(
    "Connected",
    provider.is_connected()
)

notes = (
    phrase_one,
    phrase_two,
    phrase_three,
)

for item in notes:
    print(item)

output(
    "Nonce",
    transaction["nonce"]
)

output(
    "Gas",
    transaction["gas"]
)

output(
    "Signature",
    len(signature)
)

if signature:
    print(
        "Contract interaction signed"
    )

print(
    "Execution complete"
)
```
