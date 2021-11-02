
## batch requests

A batch request is a method for sending several unique requests to the network all at once.

The requests are sent as an array filled with request objects. Results are returned in the order of received requests.

::: tip

Avoid sending requests that depend on each other. For example, do not send a coin activation and a balance request to that coin in the same batch.

Such requests result in non-deterministic behavior, as the AtomicDEX API may or may not execute the requests in the desired order.

:::

#### Arguments

| Structure       | Type                       | Description                                                                   |
| --------------- | -------------------------- | ----------------------------------------------------------------------------- |
| (none)          | array of objects           | request objects to be executed in parallel                                    |

#### Response

| Structure       | Type                | Description                                                                                                                                                                                                     |
| --------------- | ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| (none)          | array of objects    | the results, provided in the order of received requests; this may contain null elements                                                                                                                         |

#### :pushpin: Examples

#### Command

```bash
curl --url "http://127.0.0.1:7783" --data "[
{\"method\":\"electrum\",\"coin\":\"KMD\",\"servers\":[{\"url\":\"electrum1.cipig.net:10000\"},{\"url\":\"electrum2.cipig.net:10000\"},{\"url\":\"electrum3.cipig.net:10000\"}],\"userpass\":\"$userpass\",\"mm2\":1},
{\"method\":\"electrum\",\"coin\":\"BTC\",\"servers\":[{\"url\":\"electrum1.cipig.net:10001\"},{\"url\":\"electrum2.cipig.net:10001\"},{\"url\":\"electrum3.cipig.net:10001\"}],\"userpass\":\"$userpass\",\"mm2\":1},
{\"method\":\"electrum\",\"coin\":\"RICK\",\"servers\":[{\"url\":\"electrum1.cipig.net:10017\"},{\"url\":\"electrum2.cipig.net:10017\"},{\"url\":\"electrum3.cipig.net:10017\"}],\"userpass\":\"$userpass\",\"mm2\":1},
{\"method\":\"electrum\",\"coin\":\"MORTY\",\"servers\":[{\"url\":\"electrum1.cipig.net:10018\"},{\"url\":\"electrum2.cipig.net:10018\"},{\"url\":\"electrum3.cipig.net:10018\"}],\"userpass\":\"$userpass\",\"mm2\":1},
{\"method\":\"electrum\",\"coin\":\"BCH\",\"servers\":[{\"url\":\"electrum1.cipig.net:10055\"},{\"url\":\"electrum2.cipig.net:10055\"},{\"url\":\"electrum3.cipig.net:10055\"}],\"userpass\":\"$userpass\",\"mm2\":1},
{\"userpass\":\"$userpass\",\"method\":\"electrum\",\"coin\":\"QRC20\",\"servers\":[{\"url\":\"electrum1.cipig.net:10071\"},{\"url\":\"electrum2.cipig.net:10071\"},{\"url\":\"electrum3.cipig.net:10071\"}],\"swap_contract_address\":\"0xd362e096e873eb7907e205fadc6175c6fec7bc44\"},
{\"method\":\"electrum\",\"coin\":\"QTUM\",\"servers\":[{\"url\":\"electrum1.cipig.net:10050\"},{\"url\":\"electrum2.cipig.net:10050\"},{\"url\":\"electrum3.cipig.net:10050\"}],\"userpass\":\"$userpass\",\"mm2\":1},
{\"method\":\"electrum\",\"coin\":\"AXE\",\"servers\":[{\"url\":\"electrum1.cipig.net:10017\"},{\"url\":\"electrum2.cipig.net:10017\"},{\"url\":\"electrum3.cipig.net:10017\"}],\"userpass\":\"invalid userpass\",\"mm2\":1},
{\"userpass\":\"$userpass\",\"method\":\"enable\",\"coin\":\"ETH\",\"urls\":[\"http://eth1.cipig.net:8555\"],\"swap_contract_address\":\"0x7Bc1bBDD6A0a722fC9bffC49c921B685ECB84b94\"},
{\"userpass\":\"$userpass\",\"method\":\"enable\",\"coin\":\"BAT-ERC20\",\"urls\":[\"http://eth1.cipig.net:8555\"],\"swap_contract_address\":\"0x0d8775f648430679a709e98d2b0cb6250d2887ef\"}
]"
```

<div style="margin-top: 0.5rem;">

<collapse-text hidden title="Response">

#### Response

```json
[
  {
    "address":"RR5ecgYgykX8NCjR5zjiHMLy7F62LZUecQ",
    "balance":"9.8688213",
    "coin":"RICK",
    "locked_by_swaps":"0",
    "required_confirmations":1,
    "requires_notarization":false,
    "result":"success"
  },
  {
    "address":"RR5ecgYgykX8NCjR5zjiHMLy7F62LZUecQ",
    "balance":"4.40662368",
    "coin":"MORTY",
    "locked_by_swaps":"0",
    "required_confirmations":1,
    "requires_notarization":false,
    "result":"success"
  },
  {
    "error":"rpc:295] Userpass is invalid!"
  }
]
```

</collapse-text>

</div>