#!/usr/bin/env python3
"""
Command-line interface for Anonymous SMS Sender
"""

import click
from sms_sender import SMSSender
import json
from datetime import datetime

@click.group()
def cli():
    """
    Anonymous SMS Sender - Send SMS to BD numbers anonymously
    """
    pass

@cli.command()
@click.option('--number', prompt='Phone number', help='Recipient phone number')
@click.option('--message', prompt='Message', help='SMS message content')
@click.option('--show-json', is_flag=True, help='Output as JSON')
def send(number, message, show_json):
    """
    Send a single SMS
    """
    try:
        sender = SMSSender()
        result = sender.send_sms(number, message)
        
        if show_json:
            click.echo(json.dumps(result, indent=2))
        else:
            if result.get('status') == 'success':
                click.secho(f"✓ SMS sent successfully", fg='green')
                click.echo(f"Message ID: {result.get('message_id')}")
            else:
                click.secho(f"✗ Failed to send SMS", fg='red')
                click.echo(f"Error: {result.get('message')}")
    
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg='red')

@cli.command()
@click.option('--file', type=click.File('r'), prompt='CSV file with phone numbers', help='Path to CSV file')
@click.option('--message', prompt='Message', help='SMS message content')
@click.option('--show-json', is_flag=True, help='Output as JSON')
def bulk_send(file, message, show_json):
    """
    Send bulk SMS from a CSV file
    """
    try:
        # Parse phone numbers from CSV
        phone_numbers = [line.strip() for line in file if line.strip()]
        
        sender = SMSSender()
        result = sender.send_bulk_sms(phone_numbers, message)
        
        if show_json:
            click.echo(json.dumps(result, indent=2))
        else:
            click.echo(f"Total: {result['total']}")
            click.secho(f"Successful: {result['successful']}", fg='green')
            click.secho(f"Failed: {result['failed']}", fg='red')
    
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg='red')

@cli.command()
@click.option('--show-json', is_flag=True, help='Output as JSON')
def balance(show_json):
    """
    Check SMS balance
    """
    try:
        sender = SMSSender()
        result = sender.check_balance()
        
        if show_json:
            click.echo(json.dumps(result, indent=2))
        else:
            if result.get('status') == 'success':
                click.secho(f"✓ Balance: {result.get('balance')} {result.get('currency', 'BDT')}", fg='green')
            else:
                click.secho(f"✗ Error: {result.get('message')}", fg='red')
    
    except Exception as e:
        click.secho(f"Error: {str(e)}", fg='red')

if __name__ == '__main__':
    cli()
