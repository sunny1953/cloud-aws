#!/bin/bash
sudo apt update && sudo apt upgrade -y
sudo apt install apache2 php php-fpm php-cli php-xml php-curl php-zip php-gd php-mbstring php-intl php-json php-bcmath php-gmp php-imagick php-common php-apcu -y

cd /var/www
sudo wget https://download.nextcloud.com/server/releases/latest.tar.bz2
sudo tar -xjf latest.tar.bz2
sudo chown -R www-data:www-data nextcloud

sudo tee /etc/apache2/sites-available/nextcloud.conf <<EOF
<VirtualHost *:80>
    DocumentRoot /var/www/nextcloud
    ServerName YOUR-EIP-OR-DOMAIN

    <Directory /var/www/nextcloud/>
        Require all granted
        AllowOverride All
        Options FollowSymLinks MultiViews
    </Directory>
</VirtualHost>
EOF

sudo a2ensite nextcloud.conf
sudo a2enmod rewrite headers env dir mime
sudo systemctl restart apache2
