<?php
$CONFIG = array (
  'trusted_domains' =>
  array (
    0 => 'YOUR-EIP',
  ),
  'objectstore' => array(
    'class' => '\\OC\\Files\\ObjectStore\\S3',
    'arguments' => array(
      'bucket' => 'your-bucket-name',
      'region' => 'your-region',
      'use_path_style' => false,
      'autocreate' => false,
    ),
  ),
  'datadirectory' => '/var/www/nextcloud/data',
  'installed' => true,
);
