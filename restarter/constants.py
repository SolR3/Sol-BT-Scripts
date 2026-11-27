# Standard imports
import re


# Constants
DEFAULT_UPDATED_THRESHOLD = 1500
DEFAULT_VTRUST_THRESHOLD = 0.01
DEFAULT_MEM_THRESHOLD = 95  # percentage of total memory used
DEFAULT_STOPPED_LOGS_THRESHOLD = 30
DEFAULT_LOG_ERRORS_RESTART_WAIT_TIME = 3
DEFAULT_STOPPED_LOGS_RESTART_WAIT_TIME = 20

RESTARTER_PREFIX = "RESTARTER"

RED_X = "\u274C"
RED_QM = "\u2753"
RED_EP = "\u203C\uFE0F"
AT_GREGBEARD = "<@297973047326146570>"
AT_SOL = "<@711033117485301811>"
AT_RYSJOL = "<@795991134706991126>"
AT_USERS = " ".join([AT_GREGBEARD, AT_SOL, AT_RYSJOL])
DISCORD_MONITOR_URL = (
    "https://discord.com/api/webhooks/1328849265765777468/"
    "yJg07DYWLJyiFZgZPaLGTmFEwiAu2JWW5osyjFVoqlMWT66JBbV9_FOcslvDdtibtcR0"
)
DISCORD_MONITOR_GIT_REPO_URL = (
    "https://discord.com/api/webhooks/1540374974051782696/"
    "w8R4RQ33Obr2jQt_uDc4_4m3umeKZqXQ2vIFtKp6NPg4CiMY5j477m8BvzD9XbQQ2nXx"
)

RESTARTER_GIT_PATHS = ["bin/restart_bad_validator", "restarter"]

# Debugging
DEBUG = False

BLACKLIST_REGEXES = (
    (r"blacklist", re.IGNORECASE),
    (r"403.+Forbidden", 0),  # re.NOFLAG doesn't exist in python 3.10
)
BLACKLIST_EXCLUDE_SEARCH_REGEXES = ()
# (
#     r"reconnect_blacklist pruned",  # sn2
#     r"UnknownSynapseError",  # sn7, sn74, sn128
#     r"blacklist_fn took",  # sn8
#     r"Set dynamic config",  # sn12: setting some BLACKLIST-related env var
#     r"Evicting expired miner blacklists",   # sn12
#     r"reddit\.com",  # sn13
#     r"tweet_id=",  # sn13
#     r"Judge response unparseable",  # sn15
#     r"validator\.api\.registry_blacklist",  # sn19: module for blacklisting miners
#     r"validator\.verification\.blacklist",  # sn19: module for blacklisting miners
#     r"twitter_content_relevance",  # sn22: contains twitter content which could have the word "blacklist" in it
#     r"Failed to decode JSON object",  # sn22: contains twitter content which could have the word "blacklist" in it
#     r"Verdict:",  # sn22: more twitter stuff
#     r"(GET|POST) /blacklist-xxx HTTP/1\.1",  # sn34
#     r"/plugins/spamx/BlackList\.Examine\.class\.php",  # sn34, sn67
#     r"https://api\.almanac\.market/api/v1/trading/trading-history",  # sn41
#     r"loaded \d+ blacklisted hotkeys",  # sn44
#     r"https://photon\.komoot\.io",  # sn54
#     r"tensorauth\.qbittensorlabs\.com/token",  # sn63
#     r"Found \d+ blacklisted miners to exclude",  # sn64
#     r"session_id=",  # sn67: scraping something off internet that happens to have "blacklist" in it
#     r"tool call completed",  # sn67
#     r"Set scores to 0 for blacklisted UIDs",  # sn74
#     r"not registered\.",  # sn74
#     r"Blacklist fetch failed",  # sn78
#     r"Blacklist unavailable",  # sn78
#     r"Miner .*is BLACKLISTED",  # sn96
#     r"Blacklist check timeout",  # sn96
#     r"(GET|POST) /v1/[\w/]+ HTTP/1\.1",  # sn103: seems innocuous
#     r"recipient_hotkey=5D7jkdtPJjLv635hUiXFa4cTnZsw7x8CCsd1czj3pk9bz5f7",  # sn103: Kraken's vali hotkey...who knows
#     r"https://minos-r2-proxy\.minos-ai\.workers\.dev",  # sn107
#     r"Invalid submission for hotkey",  # sn108: blacklisted miners
#     r"Got task:",  # sn114
#     r"https://platform\.thesoma\.ai/validator/submit_swebench_validation_score",  # sn114
#     r"hotkey_not_in_metagraph\.",  # sn128: blacklisted miners
# )
BLACKLIST_EXCLUDE_MATCH_REGEXES = ()
# (
#     r"blacklist:",
#     r"INFO:     connection rejected \(403 Forbidden\)",
# )
BLACKLIST_EXCLUDE_HOTKEY_REGEX = r"(?P<key>5[a-zA-Z0-9]{47})"
# (
#     r"Key is blacklisted: (?P<key>5[a-zA-Z0-9]{47})",
# )

RIZZO_COLDKEY = "5FuzgvtfbZWdKSRxyYVPAPYNaNnf9cMnpT7phL3s2T3Kkrzo"
MULTI_UID_HOTKEYS = (20, 70,)
RIZZO_HOTKEYS = {
    1: "5D1saVvssckE1XoPwPzdHrqYZtvBJ3vESsrPNxZ4zAxbKGs1",
    2: "5GWo5GoUpEXeX4VMg32eudaryBbNRWZo39uwiSqCEzZSX9s2",
    3: "5He5TL2hHRjU2R6MsPEwMUw4DTZnL9vszPwtCHag3vuDEjs3",
    4: "5F4pBNBg9JYUGk73ahd4vojhEJsoJNgDKNkGD2p7GHcZ6us4",
    5: "5CrJSaSUfYjuXdvoSgDzvvnxLScF3Rn8XFQaJ63WjKuymCs5",
    6: "5FEZFDwD9LrY55FSBQKEEUDo7biWa3MPRXHeaChHuuKG6is6",
    7: "5EUqYQaU8JHYVFx8Tckj3wr7KqujJMNBQTD8Li6ahYnfUjs7",
    8: "5DkVUF5APWRLLwLYJtZ48g71E4KyksaS2h6YC8LzrRSUR4s8",
    9: "5DRw8PR445TJucdq41t8JWfJBAobMKbS48NpDJogZ5CcZJs9",
    10: "5CDnwKeAereYBBpp6Cm723RMNiEjAPjaPLouQSKC625mCs1o",
    11: "5GZGoeDmDjTXj5bygq5o1J9uhiUPu21v3pj9U5FDrduSfs11",
    12: "5HKxhdGD5L4eoCywrW33aXYqsGM6WKzKvGjpk3jeE1MiAs12",
    13: "5H1ZCd4QnUdZCyMtKKAF4h6symfhMP3ACWawZJcNRC6hKs13",
    14: "5GRhNwkjgGwLmQdJpo2UBDephy4f1qDQzGJnKYWvHcSYBs14",
    15: "5FRa6jo542HuMNpZc9u5fE1uwJVNd5pMbKeoakzbkaCkLs15",
    16: "5GVwX9o86zh6BB2doUxWtV7iTcRc8weW1nPgo6aYkoSq5s16",
    17: "5CAXtLZwVj4aav8uk1GsPvdDmF9E5gV9rTEvfdSzNCsmZs17",
    18: "5G1G2kJPomq9xJttsfvX3XchywHvS1o2qUFCoUkPo5ShZs18",
    19: "5DCQd5vksHiBbShG5h8Y7NX3VebyHRGQGedX1Tmn8oFhDs19",
    20: "5ExaAP3ENz3bCJufTzWzs6J6dCWuhjjURT8AdZkQ5qA4As2o",
    21: "5HpZnAoVszxJjiyjkLqNmZXwDXHgF9NpbM9VAVJXD97pms21",
    22: "5FBk8NbxWLRboCqEL2oj1KXwSmmaC1nFmBBL4AzLEN5Qjs22",
    23: "5FsvvvUFcLvkpbuTZVURre6r1z16qwFtjh4YrznDVNP5ps23",
    24: "5CFVuUA496F4S417ZW9Yk6pZiKseAMTyG7fhG9zDU684vs24",
    25: "5E9vRSxypx39uaz747ZbwA2ey6gFGqFbxU6FuoaVd37KQs25",
    26: "5DWyg7EkJ76uUM71Uv5G4h9rrfqJdkyrsAm3J26Dntaucs26",
    27: "5FsNmzUoNRYLF4MvNyTAJA549ZksuuBtbXo5xuHp7iXoVs27",
    28: "5F1UJWEFGkUcyJvfAN2T3SePGP5PgXu6fmmVfUdfKhUe6s28",
    29: "5G72cxTnxfyjD7EdhEthfe51GXY7hH3uaFHB8BhQ28oUEs29",
    30: "5FXHo9q4XBaD9zmdJ1b1wfECANw1LosjawfqZ1ugKJ2jYs3o",
    31: "5CkJ2LxMMuidAGUFn8X7Np1f8JShEzM9meTkviADmS14Ms31",
    32: "5HT7Mh62VZWTQ8BEm48CW9FZUzg44aBqcJm5R268dmwPms32",
    33: "5FZe9Mpo5dLXfhGZ4VjRnw6dmz9LVPp6nzqPyDfaS9BLKs33",
    34: "5EUQ8xz58REZ25sPPCMEgxVcnLynXyD7RWzNUeUcDSGYMs34",
    35: "5CoDR6FSgD1gj75F6cXeiQBVayXrzpcwKAbWfjQPRhnNts35",
    36: "5C5xWaJRpgdmdq1m6MHvgoABCGS2SC9h6Bvb9T6bQcVhhs36",
    37: "5Gs7Haud4RHNhvm2AN1q1StxvVch1jZNm8Ab6P5aCyXQNs37",
    38: "5FWvzgKYhu1nEXJERw6HHVZB1DKY9uMzerke4WHSSkVJPs38",
    39: "5E6rEz2i9PpdLcANpw5DE4WJMF2DbLzGPiRvZCznbp1svs39",
    40: "5GBUVT6eJHSU8vNBp6L6WGAmed4yf9hF5pqn9Y3iZ5njns4o",
    41: "5CmJzrj2vVGnpYHWoKRMRkntsgRJjzfFmbgZMXu4Rg2wEs41",
    42: "5DAP6nAavo4HgvkoUaZDVDBzfGzjc8AgG9o2Zga4irQqzs42",
    43: "5FhfG938jggJhQX88zELojWpUEoKu2PgBnoFXnh3cs1CYs43",
    44: "5EP6ARde6uYsWA6aTdeNkCesS7zwNmrnTSE1xMNMHyribs44",
    45: "5DnNzmms8Pg7YekmHsDjJXKUMYeBG8ziM9nMj19pfiH5vs45",
    46: "5Ff4i1yuQbLPqoRkxanYAZoRiJcNLaAnDoJWso5UZw92es46",
    47: "5E6tY1M7B4s8xtRg4QhUTVCC7V73jBy27x9gxmfBTRhims47",
    48: "5CPdzg3iv7w3tj9WkhSxRct5YrhTPd6sSY7mn5x5Y7YCXs48",
    49: "5EPdhbd4RzzRiPbEXssg6fQ3s8CU1M8kLG2L2WiXghCSas49",
    50: "5Ci3icAs5c9vMUFkjT1nDqfD8N8hXEFkgfe161aT7AYB1s5o",
    51: "5HmG5VN4MjnGX9nvr4muMAhGMHcADhhKeTreMTkTdkCr6s51",
    52: "5F9PB8E4sknh2rPcBsC5MLReP5hWg3cxnPvXj7By7yYJfs52",
    53: "5CArYVbJB9BiEVDvYrEeMKn9xgYq5VUCBmV4Ey3hVKRTgs53",
    54: "5GQqAhLKVHRLpdTqRg1yc3xu7y47DicJykSpggE2GuDbfs54",
    55: "5HC89ZBDkB6SEeeVN7bn8k5EvK6NPRL5MjVkFobsRjDNas55",
    56: "5GWksn9hpS3LWSSn6mzAqQwQtjyBQqXwK1Lq9ghK4Z84Ds56",
    57: "5CnjBb99HrEwEAav3WW9TH99fLKvi51EpEcwpokJAA9JRs57",
    58: "5D8GfQFmkCc8V434p5RLwZrWVCTGJfqaYUT9oGzugvGc9s58",
    59: "5EJShjU6gLWPj83sniu4iB25VNR5DWy7PPw4uoi3EAZGks59",
    60: "5E4Grhiu6gNb1KJ38zpYr9dwwYpViDXMksNYxDeppv84js6o",
    61: "5ECKL59gbSMghFSYqsBJEQ2HGa3zCm56A2mRX46yGxBv7s61",
    62: "5GuRsre3hqm6WKWRCqVxXdM4UtGs457nDhPo9F5wvJ16Ys62",
    63: "5GzjAcUcD3pFk5ybJ1qP4tMfnyk2Kh3SX8R2kMQwPU2dTs63",
    64: "5HTn5NcpCMabvHysyESrNirifM4GQqQJSnBT64kM7qCBas64",
    65: "5HY9hGb2tY5zjjcbS1puJoQQXo1cYMrwWnpTeMYRbQjgxs65",
    66: "5GgEAyGk7RJHbm2twPnZEFooXZa1JSUPkv8ysnWaneVeLs66",
    67: "5HTPDpG81FaLZCxJFaVZzg9qUhzFzEYStYk54gWCDKmXrs67",
    68: "5EXXUEhZmqG9fzyURV6YfqEEAHK1gwrKpfVD57iHgq7Wss68",
    69: "5FWeytadh3yDjSLscb2H3pJzobVEjnmjEUkShuAvcQppgs69",
    70: "5D8C2r5rkyiYrVLRjjTjnKdNQ2QbxsF1Zzat1gK2PkmWDs7o",
    71: "5GeEtY7Ars1FbSKhueoffzLHrYgw3rxn7eF6egicCbWmNs71",
    72: "5GKXPseh2DDXYC8uYs3M5MWaqfj1TDNrJdNMA4zgZ9oSis72",
    73: "5DsegbQWSYjkfthAReaN5GbPf7HqQX2EbTZoDhWATRFxYs73",
    74: "5CthoCAywg2TS5J8G62YmACkDHF1mgCyX1G1ch8EC6Dv6s74",
    75: "5F9u6pymyXKHZWn1BSmimT9ux5LST9DRXiRHT8NQwTYpFs75",
    76: "5DFomeX7ypyMbzpQpg5DMDjDr7KEmUSic8agSd9YNDdbus76",
    77: "5FEqzC97AnCJVrYtLiSwmzhpHJhdnmAwTko9ebpWTmCsas77",
    78: "5DypFQuSzKkQqKFNsa5Xgg8qNxkV5UPDhtnXRaj7jHxDbs78",
    79: "5GKj3UR5WchME5QKgzWY3j383qaYz3WuvHrhxS1t9MzF8s79",
    80: "5EPQVhNs7xBjw3mhDsv5qyViJzn8YwpGLUQsLzCCFCn7Ns8o",
    81: "5GneYj1pgFiZz1CM2m9W7aiJb3cdskqBERq8bsTvFg948s81",
    82: "5CDgbBhSpePngE1Ef3LTvfu3opMD2wEXn4NqfUfJXDm5Ks82",
    83: "5CJmEokTjtqe4bsXsNfEzTv9bjW26R4A4iYS7hi1nz5p4s83",
    84: "5CUbSHpf2AAMvsyKztvaF8BgoMmPAUdLLB1oYNmn23Mcts84",
    85: "5EUqqYFhNeYbZCm6UTQ3SULNDibNs2ZVjukV8pqeYZA6ms85",
    86: "5F9FAMhhzZJBraryVEp1PTeaL5bgjRKcw1FSyuvRLmXBds86",
    87: "5GTy4rwwqLnpPTGRPJGhELWXpqnsnwacRuRLFXWMHj4Wks87",
    88: "5Enr7Tyn2G3hFNcpRYoLFaLTQssyKwkB2r3gufNKarzDZs88",
    89: "5GQi6E5iK1sB7BdRkZyqhFL2VvHeQCGwsQQUL3ZrZXk59s89",
    90: "5G93HXFjvF7PNoVse1y1TSCDL8y4sbocN9vx4Hn1dkSPss9o",
    91: "5D9huaJLhdkmRTjJ3qyHtSFhj7yYUNqsE92DEJHvnBBWBs91",
    92: "5CSLw6MTmuYkaJZMJ3jS2uCgNqXwxCJ3B1FsHAM7kjWtcs92",
    93: "5FUPAUQPGXUqWvAn71qWKMaZjjWGbsEVjVuQoCRekUwvHs93",
    94: "5F2SaUVxK3mb2WnzZiEaHLA3CssR9ATXfPfdkWzcfgaR9s94",
    95: "5HYDvnBMpMSh1VM8cJV7GmhQuPG9ShnLCsSc4h1UnaxL6s95",
    96: "5CwLbF27c41nygMoGYqyhYkbifm2MfJyknWJLCVJzvjaxs96",
    97: "5Gs5B4KZDmxax8T3vPaYM8bNQLWyCjjsUDBoBTKaXZ15Qs97",
    98: "5H3RU1zKtVVYjW75c6QHo7n3qnP9TfXSEGFDoGUChGjbns98",
    99: "5CrGhhemVi8e77LRpogbQEvuqvBssaEYz2EzrUfNR5bJ1s99",
    100: "5F3q47PxU4SjH49HWoUtRhfy8q4aShhx3yQHPHPpSo23s1oo",
    101: "5FnFUXkjerRPXqC2t8sEZNHFerobwmE8ZUAfzjCjVazzs1o1",
    102: "5DAjvdMgvyBGQ1WHWchdu2gJv8yYVwUy8guY67Ytcp6Rs1o2",
    103: "5FJ4NPCaw9Mzj1mBa8opyk9kaab7RCuSBqA64akkw9b8s1o3",
    104: "5EWmTBPfx1JqqKfkR5ZnhidFuF5HeAvuhSCbiQBskicQs1o4",
    105: "5FmsqfCNY2RR42VHG2UH3fkg25HxrJDRhwm97gftNj1hs1o5",
    106: "5Coy5vsw42ZNHZieVPn5pCNdG7A3nq8R4LrMwnffSgdzs1o6",
    107: "5CGKJv9qfyWkYKAJsG4zW6SrxLkBeRgRL9v5AYy4uQ6is1o7",
    108: "5H99nv2hD8MkyiuPLXkLgGvghF3ZyrBULt7HVJZ8WLQjs1o8",
    109: "5Fh7wcBuW2d2qzZTwJ6gbQkxV37wHQpfApo7BMriEFxns1o9",
    110: "5GNsmgiydC6sC9HLhs435cegTm73YfDWXNFsSxcUJiSps11o",
    111: "5Gx1onS4YbtK1qDRSqhdVtjjwd5jKm81NPUD9FbCLPYVs111",
    112: "5CVNNzXQFC5iKh4Zy729LTKAKRm48tiAaAJ3JFpjmtVds112",
    113: "5F7b8yV8SMMoB8RajYhSBUir6jL1Nsb4YbtDSVJy2RxJs113",
    114: "5Hmch6d6hc3ASpWvPMQuuKJc4h6wviu8LDMZ7SvjbaDhs114",
    115: "5HpdErNxQCaAuhESgs3fC4TQ9YehxbfNCYK3CS2YBSjfs115",
    116: "5DJYCz1kSbNEdSF3SfPPZkUDvGNQykW2K6d7XsSPKXATs116",
    117: "5C88hCYVDVkp8UCaf3G8WT6Qoi9Qj8dEeBGx1kH6R51ys117",
    118: "5CFtzzb4vym9eysfeF9cxxp6D7gksuUVTKYNq1mchnrMs118",
    119: "5FHLhcVcP2vNxpBPUfeb3MmUqowPMKj2NLs2CcLpZfuns119",
    120: "5DUP7VmjwWB2LuhHXfb5emLxKuKVhXCze5uVuBQD4aXHs12o",
    121: "5GWHesgxgrbeUTtQhpVhcVexFK2gbRJwAkU2JX2LdWRSs121",
    122: "5CZoa8Uw2GjkHfg3vybiiG5iGGAqqbDR6BdvhqJbj2Avs122",
    123: "5GzaskJbqJvGGXtu2124i9YLgHfMDDr7Pduq6xfYYgkJs123",
    124: "5FKk6ucEKuKzLspVYSv9fVHonumxMJ33MdHqbVjZi2NUs124",
    125: "5HCHD7JoKGbYLUZBN9JCokGjTTGTn9SZiQ7pCYrpcMyFs125",
    126: "5HmkWGB5PVzKCNLB4QxWWHFVEHPAbKKxGyoXW7Evs38gs126",
    127: "5G8pZG5zKEuhykkCYifxYhhXtyWWg6XuGHHkJxmZjgHhs127",
    128: "5EAb8sesrpfVi9ftcsgKkM7RfHbYotdz53hGCEZmkrpLs128",
    129: "5G6rcr2nTawbXmXBB11NyWAY2ggzv2KYjPNWKgedupuKs129",
    130: "5GR3NNHQJPfFGc4F9Q9NUWNjJVPabWJgW4Z8umoBsjqks13o",
    131: "5HpvGptY4RjAQsTTHmba8Kf5izDeV9NdRaJ7EU5dzsDUs131",
    132: "5DCioJaQVUQKpPpgZyo9GdRaZV5ycFYmA6He3Gy6msmss132",
    133: "5Cch3QZ3bfUAEL6BSkptV3phoxTappp7kfDqhTEtms2xs133",
    134: "5HpcrPNTqgCuBW64aPEnMcJP4Mhq3eexeqjqbYyCGEhUs134",
    135: "5EPWMkKghnE5mEYJW9Gg4JjHWqZacrkFc2NF6b3G1DbXs135",
    136: "5FpfVZoLFDuhdiGnqHGgSBo1VQWiXxsLJAxZoJ25oEeFs136",
    137: "5DPRcWydDGjsBz2W4p7jrHC77WT9W7KSCrpP2jt4yj5Rs137",
    138: "5G4dA7iL2sB7KqetBtmQ3PeP5pcxEpxG1YYSctCb2dwrs138",
    139: "5FEbYmktWr8tYU6shg8iNHWG4jwWMbb5iCFqaPL49iRHs139",
    140: "5FnvKSaHwdvQVARNE2234u2Kkeon8aAo3X37Y5bXPW9xs14o",
    141: "5ELpdN3pQHeTCAhre9zZhDEZn57JjFrb6bUD6QycQKi2s141",
    142: "5Eni9QPVywFUV3TEtCmrSDvR8t1Dj5izZJJ6tDnJA9YCs142",
    143: "5GeB9EVAEKeT8i3pEiybgXczDLsfFuKKdoorzrHWr32Xs143",
    144: "5DqZ75Y5ckkUR6Ert66kYtY87rZr9JjqwWMWqWKjD47bs144",
    145: "5FNHj47EX7zfnWEa6yUgKYNNWe4JjojoB7Gfz5zD5gqAs145",
    146: "5GefwkTKjirCTpbbYAkF5kYvEkxKE4ge88thE7Wm6njYs146",
    147: "5DPSkroaVMWqAhBGkBYfSUz5sJghTCwcJjRVewLS8DP8s147",
    148: "5DkqaScDdzcXod4FLi6vfZsYgy1ErEyNGuVhBHzb1JRns148",
    149: "5EWWzQ1D11597nBVHR5gnCnS1HSuq5rECQQq4kzautzVs149",
    150: "5GQq1KTMz3dGmAR4nVECNcVSudxd5KjJU2PzUD5hfgNHs15o",
    151: "5GjzJB7HGMq6C5CXQKcuxbBJgeXBa299Z7v1PVgx1xXus151",
    152: "5G79RchztJ4756mNc4VKWiJ5qV7sbKfxufCy7ySXbdJFs152",
    153: "5FHnp3E991KmsPnDsBexTJnkA5bfdkA48n5S5Ss35ovVs153",
    154: "5CMG5UykjaDFrbcqnZD6acnmSv2Cf3VxaWXKXv4fjh3Ks154",
    155: "5GbRDZZBySfWV76WKWBxrNu96xb3jmdfqRuK9pTAVALrs155",
    156: "5H1eFbu2DWoY9vAbSnRVtmMPTkjBBYDTqtZeAqJKkTt1s156",
    157: "5GYLUEVxdxyW6TwPk495rCZ7gBAu37VpyATr6gyAysets157",
    158: "5E5ABMKQDa8A6P5GmDuXMXv4qfu1Rp6RHVn5SU2mHR4hs158",
}
