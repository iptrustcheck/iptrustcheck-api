<?php
// Run: php php.php 8.8.8.8
$target = $argv[1] ?? '';
$url    = 'https://iptrustcheck.com/json' . ( '' !== $target ? '/' . rawurlencode( $target ) : '' );
$ip     = json_decode( (string) file_get_contents( $url ), true );
if ( ! empty( $ip['error'] ) ) {
	exit( $ip['error'] . PHP_EOL );
}
echo "{$ip['ip']}: {$ip['city']}, {$ip['country']} ({$ip['country_code']}) - {$ip['org']} - type: {$ip['type']}" . PHP_EOL;
