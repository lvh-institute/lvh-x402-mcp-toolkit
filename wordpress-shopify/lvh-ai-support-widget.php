<?php
/**
 * Plugin Name: LVH Institute 24/7 AI Support Widget
 * Description: Drop-in AI customer support & lead capture chatbot connected to lvh.institute.
 * Version: 1.0.0
 * Author: LVH Institute Engineering
 */
if (!defined('ABSPATH')) exit;
add_action('admin_menu', function () {
    add_options_page('LVH AI Support', 'LVH AI Support', 'manage_options', 'lvh-ai-support', function () {
        echo '<div class="wrap"><h1>LVH Institute AI Support Widget</h1>';
        echo '<form method="post" action="options.php">';
        settings_fields('lvh_ai_opts');
        echo '<p><label>Bot Key: <input name="lvh_bot_key" value="' . esc_attr(get_option('lvh_bot_key', '')) . '" /></label></p>';
        submit_button(); echo '</form></div>';
    });
});
add_action('admin_init', function () { register_setting('lvh_ai_opts', 'lvh_bot_key'); });
add_action('wp_footer', function () {
    $k = esc_attr(get_option('lvh_bot_key', ''));
    if ($k) echo '<script defer src="https://lvh.institute/api/public/revenue/widget.js" data-bot-key="' . $k . '"></script>';
});
