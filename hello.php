<?php
// A first PHP script. Run it with: php hello.php
// Or serve this folder as a website: php -S localhost:8000
// then open http://localhost:8000/hello.php in Simple Browser.

function greet(string $name): string
{
    return "Hello, {$name}!";
}

$languages = ['PHP', 'Python', 'JavaScript'];
$isWeb = PHP_SAPI !== 'cli';
$newline = $isWeb ? "<br>\n" : "\n";

echo greet('PHP on Cove') . $newline;
foreach ($languages as $index => $language) {
    echo ($index + 1) . ". {$language}" . $newline;
}
echo 'PHP ' . PHP_VERSION . $newline;
