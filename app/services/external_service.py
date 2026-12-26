import asyncio
import httpx


async def fetch_api(client, url):

    response = await client.get(
        url,
        timeout=10
    )

    response.raise_for_status()

    return response.json()


async def get_research_data():

    async with httpx.AsyncClient() as client:

        results = await asyncio.gather(

            fetch_api(
                client,
                "https://jsonplaceholder.typicode.com/posts/1"
            ),

            fetch_api(
                client,
                "https://jsonplaceholder.typicode.com/posts/2"
            )

        )

    return {
        "stock_data": results[0],
        "news_data": results[1]
    }
