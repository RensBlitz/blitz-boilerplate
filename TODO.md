# Movie API Implementation Plan

## Overzicht

De setup is al werkend: een router praat tegen een service met schema-bestanden. Bouw hierop verder.

```
Router (movie_router.py)  →  Service (movie_service.py)  →  Schemas (movie.py)
```

---

## Stap 1: POST – Create Movie

### 1a – Router + basic POST
- [ ] Maak `app/routers/movie_router.py` aan
- [ ] Implementeer POST endpoint met juiste annotatie (`@router.post`)
- [ ] Accepteer tijdelijk een `str` als body
- [ ] Stuur een simpel succesbericht terug (bijv. hardcoded string of dict)

### 1b – Schema als input
- [ ] Maak `app/models/movie.py` aan met `MovieCreate` schema (`title`, `description`, `year`, `duration_minutes`)
- [ ] Vervang de `str` in het POST endpoint door `MovieCreate` als request body
- [ ] FastAPI valideert nu automatisch de input
- [ ] Stuur succesbericht terug

### 1c – Service layer
- [ ] Maak `app/services/movie_service.py` aan
- [ ] Service ontvangt movie van de router, print deze, returnt een succesbericht
- [ ] Router roept service aan en geeft het resultaat door

### 1d – ApiResponse als response
- [ ] Zorg dat de response vanuit de router een `ApiResponse` is (`message`, `status`, optioneel `data`)
- [ ] **Waarom ApiResponse?** Een uniforme response-structuur voor alle endpoints. De client weet altijd dat er `message` en `status` zijn; `data` kan de daadwerkelijke payload bevatten. Dit maakt de API voorspelbaar en documenteert zichzelf via OpenAPI.

---

## Stap 2: GET – Get Movie

### 2a – GET endpoint
- [ ] Voeg GET endpoint toe in `movie_router.py` met path parameter `{id}`
- [ ] Accepteer `id: int` in het pad
- [ ] Retourneer tijdelijk een hardcoded succesbericht

### 2b – Response schema
- [ ] Maak of gebruik `MovieResponse` schema voor de output (id, title, description, year, duration_minutes, created_at)
- [ ] Gebruik dit schema als response model voor het GET endpoint

### 2c – Service layer
- [ ] Service methode `get_by_id(id: int)` – zoekt movie op (in-memory), print id, returnt movie of `None`
- [ ] Router roept service aan

### 2d – ApiResponse + 404
- [ ] Response in `ApiResponse` formaat
- [ ] Bij niet-gevonden movie: `HTTPException(404)` met passende message

---

## Stap 3: PUT – Update Movie

### 3a – PUT endpoint
- [ ] Voeg PUT endpoint toe met path parameter `{id}`
- [ ] Accepteer tijdelijk een `str` of simpele body
- [ ] Retourneer succesbericht

### 3b – MovieUpdate schema
- [ ] Maak `MovieUpdate` schema (zelfde velden als MovieCreate, allemaal optioneel voor partial update)
- [ ] Gebruik dit als request body voor PUT

### 3c – Service layer
- [ ] Service methode `update(id: int, movie: MovieUpdate)` – update movie in store, print, retourneer geüpdatete movie of `None`
- [ ] Router roept service aan

### 3d – ApiResponse + 404
- [ ] Response als `ApiResponse`
- [ ] Bij niet-gevonden movie: `HTTPException(404)`

---

## Stap 4: DELETE – Delete Movie

### 4a – DELETE endpoint
- [ ] Voeg DELETE endpoint toe met path parameter `{id}`
- [ ] Retourneer succesbericht (bijv. `204 No Content` of simpele message)

### 4b – (Geen request body)
- [ ] DELETE heeft geen body, alleen path parameter `id` – geen extra schema nodig

### 4c – Service layer
- [ ] Service methode `delete(id: int) -> bool` – verwijder uit store, print, retourneer `True`/`False`
- [ ] Router roept service aan

### 4d – ApiResponse of 204 + 404
- [ ] Bij succes: `204 No Content` (geen body) of `ApiResponse` met bevestiging
- [ ] Bij niet-gevonden: `HTTPException(404)`

---

## Verify

- [ ] Test alle endpoints via `/docs` of `curl`
- [ ] Controleer HTTP status codes (201, 200, 404, 422, 204)
