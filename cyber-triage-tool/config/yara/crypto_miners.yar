/*
    YARA Rules for Cryptocurrency Miner Detection
*/

rule Crypto_Miner_Strings
{
    meta:
        description = "Common cryptocurrency miner strings"
        author = "Cyber Triage Team"
        severity = "high"
    
    strings:
        $miner1 = "stratum+tcp://" nocase
        $miner2 = "xmrig" nocase
        $miner3 = "monero" nocase
        $miner4 = "cryptonight" nocase
        $miner5 = "mining pool" nocase
        $miner6 = "hashrate" nocase
        $miner7 = "donate-level" nocase
        
    condition:
        2 of them
}

rule Bitcoin_Wallet_Address
{
    meta:
        description = "Bitcoin wallet address pattern"
        author = "Cyber Triage Team"
        severity = "medium"
    
    strings:
        $btc = /[13][a-km-zA-HJ-NP-Z1-9]{25,34}/
        
    condition:
        $btc
}
