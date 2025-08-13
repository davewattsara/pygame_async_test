import pygame
import pygame.freetype
import pygame.event
import asyncio


async def main():
    pygame.init()

    screen_width = 800
    screen_height = 600
    screen_size = (screen_width, screen_height)
    screen = pygame.display.set_mode(screen_size)
    running = True
    font = pygame.freetype.Font(None)
    event_queue: asyncio.Queue[pygame.event.Event] = asyncio.Queue()

    display_text(screen, font, "Waiting for space")

    # asyncio.run(my_coroutine(screen, font, event_queue))
    loop = asyncio.get_event_loop()
    loop.create_task(my_coroutine(screen, font, event_queue))

    while running:
        for event in pygame.event.get():
            match event.type:

                # Quit event
                case pygame.QUIT:
                    running = False
                
                # Keyboard Event
                case pygame.KEYDOWN:
                    await event_queue.put(event)
                case _:
                    pass
            
            await asyncio.sleep(0)

def display_text(screen: pygame.Surface,
                 font: pygame.freetype.Font,
                 text: str) -> None:
    screen.fill((255, 255, 255))
    rendered_text = font.render(text, size=20)[0]
    screen.blit(rendered_text, (0, 0))
    pygame.display.flip()

async def wait_for_keyboard(
        key: int,
        event_queue: asyncio.Queue[pygame.event.Event]):
    done = False
    while not done:
        e = await event_queue.get()
        if e.type == pygame.KEYDOWN and e.key == key:
            print("key pressed")
            return None

async def my_coroutine(
        screen: pygame.Surface,
        font: pygame.freetype.Font,
        event_queue: asyncio.Queue[pygame.event.Event]):
    await wait_for_keyboard(pygame.K_SPACE, event_queue)
    display_text(screen, font, "Now waiting for A")
    await wait_for_keyboard(pygame.K_a, event_queue)
    display_text(screen, font, "Coroutine Done")

if __name__ == "__main__":
    asyncio.run(main())