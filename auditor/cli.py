import click
@click.command()
@click.option('--region', default='eu-central-1', help='AWS region to audit')
@click.option('--profile', default=None, help='AWS CLI profile to use')
@click.option('--output', default=None, help='Output format (table, json, csv)')
def main(region, profile, output):
    click.echo("AWS auditor resource starting...")
    click.echo(f"Region: {region}")
    click.echo(f"Profile: {profile}")
    click.echo(f"Output format: {output}")

if __name__ == '__main__':
    main()
